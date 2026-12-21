"""A durable stream and idempotent projection, connected over loopback HTTP."""

import argparse
from contextlib import closing, contextmanager
import json
import multiprocessing as mp
import os
from pathlib import Path
import sqlite3
import tempfile
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.request import Request, ProxyHandler, build_opener

# Amounts are integer cents; ids are stable order identifiers.
ORDERS = [
    ("o1", "alice", 1200),
    ("o2", "bob", 500),
    ("o3", "alice", 300),
    ("o4", "bob", 700),
]


@contextmanager
def connect(path):
    with closing(sqlite3.connect(path, timeout=5)) as db, db:
        yield db


def initialize(stream, sink):
    with connect(stream) as db:
        db.execute(
            "CREATE TABLE orders (id TEXT PRIMARY KEY, account TEXT, cents INTEGER, acked INTEGER DEFAULT 0)"
        )
        db.executemany(
            "INSERT INTO orders (id, account, cents) VALUES (?, ?, ?)", ORDERS
        )
    with connect(sink) as db:
        db.execute("CREATE TABLE applied (id TEXT PRIMARY KEY)")
        db.execute(
            "CREATE TABLE accounts (account TEXT PRIMARY KEY, orders INTEGER, cents INTEGER)"
        )
        db.execute("CREATE TABLE stats (duplicates INTEGER NOT NULL)")
        db.execute("INSERT INTO stats VALUES (0)")


def serve(stream, ready):
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def reply(self, value):
            data = json.dumps(value).encode()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)

        def do_GET(self):
            with connect(stream) as db:
                if self.path == "/next":
                    row = db.execute(
                        "SELECT id, account, cents FROM orders WHERE acked=0 ORDER BY rowid LIMIT 1"
                    ).fetchone()
                    self.reply(row)
                elif self.path == "/lag":
                    self.reply(
                        db.execute(
                            "SELECT COUNT(*) FROM orders WHERE acked=0"
                        ).fetchone()[0]
                    )
                else:
                    self.send_error(404)

        def do_POST(self):
            if self.path != "/ack":
                self.send_error(404)
                return
            order_id = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
            with connect(stream) as db:
                changed = db.execute(
                    "UPDATE orders SET acked=1 WHERE id=?", (order_id,)
                ).rowcount
            self.reply({"found": bool(changed)})

    server = HTTPServer(("127.0.0.1", 0), Handler)
    ready.send(server.server_port)
    ready.close()
    server.serve_forever()


def request(port, path, payload=None):
    data = None if payload is None else json.dumps(payload).encode()
    req = Request(
        f"http://127.0.0.1:{port}{path}",
        data=data,
        headers={"Content-Type": "application/json"},
    )
    # Keep loopback traffic on this machine even when an HTTP proxy is configured.
    with build_opener(ProxyHandler({})).open(req, timeout=3) as response:
        return json.load(response)


def worker(port, sink, crash):
    for _ in range(100):  # bound retries if the protocol is broken
        order = request(port, "/next")
        if order is None:
            return
        order_id, account, cents = order
        # The dedupe marker and account update commit together, before the ack.
        with connect(sink) as db:
            inserted = db.execute(
                "INSERT INTO applied VALUES (?) ON CONFLICT(id) DO NOTHING", (order_id,)
            ).rowcount
            if inserted:
                db.execute(
                    "INSERT INTO accounts VALUES (?, 1, ?) ON CONFLICT(account) DO UPDATE SET orders=orders+1, cents=cents+excluded.cents",
                    (account, cents),
                )
            else:
                db.execute("UPDATE stats SET duplicates=duplicates+1")
        if crash:
            os._exit(23)  # committed to sink, but deliberately not acknowledged
        if not request(port, "/ack", order_id)["found"]:
            raise RuntimeError("acknowledgement rejected")
    raise RuntimeError("worker exceeded delivery limit")


def run_demo(directory, crash=True):
    stream, sink = (
        str(Path(directory) / "stream.sqlite"),
        str(Path(directory) / "sink.sqlite"),
    )
    initialize(stream, sink)
    ctx = mp.get_context("spawn")
    receive, send = ctx.Pipe(duplex=False)
    server = ctx.Process(target=serve, args=(stream, send))
    server.start()
    send.close()
    try:
        if not receive.poll(5):
            raise RuntimeError("stream service did not start")
        port = receive.recv()
        initial_lag = request(port, "/lag")

        def run_worker(should_crash, expected):
            process = ctx.Process(target=worker, args=(port, sink, should_crash))
            process.start()
            process.join(10)
            if process.is_alive():
                process.terminate()
                process.join()
                raise RuntimeError("worker timed out")
            if process.exitcode != expected:
                raise RuntimeError(
                    f"worker exit {process.exitcode}, expected {expected}"
                )

        if crash:
            run_worker(True, 23)
        interrupted_lag = request(port, "/lag")
        with connect(sink) as db:
            (interrupted_applied,) = db.execute(
                "SELECT COUNT(*) FROM applied"
            ).fetchone()
        run_worker(False, 0)
        final_lag = request(port, "/lag")
        with connect(stream) as db:
            expected = db.execute(
                "SELECT account, COUNT(*), SUM(cents) FROM orders GROUP BY account ORDER BY account"
            ).fetchall()
            source_ids = {r[0] for r in db.execute("SELECT id FROM orders")}
        with connect(sink) as db:
            actual = db.execute(
                "SELECT account, orders, cents FROM accounts ORDER BY account"
            ).fetchall()
            applied_ids = {r[0] for r in db.execute("SELECT id FROM applied")}
            duplicates = db.execute("SELECT duplicates FROM stats").fetchone()[0]
        return {
            "initial_lag": initial_lag,
            "interrupted_lag": interrupted_lag,
            "interrupted_applied": interrupted_applied,
            "final_lag": final_lag,
            "duplicates": duplicates,
            "accounts": actual,
            "orders": sum(r[1] for r in actual),
            "total_cents": sum(r[2] for r in actual),
            "reconciled": final_lag == 0
            and actual == expected
            and applied_ids == source_ids,
        }
    finally:
        receive.close()
        server.terminate()
        server.join(5)
        if server.is_alive():
            server.kill()
            server.join()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--no-crash", action="store_true", help="run without the injected crash"
    )
    args = parser.parse_args()
    with tempfile.TemporaryDirectory(prefix="replay-lab-") as directory:
        result = run_demo(directory, crash=not args.no_crash)
        stage = "after crash" if not args.no_crash else "before worker"
        print(
            f"lag: {result['initial_lag']} -> {result['interrupted_lag']} {stage} -> {result['final_lag']} after completion"
        )
        print(f"sink orders {stage}: {result['interrupted_applied']}")
        print(f"duplicate deliveries: {result['duplicates']}")
        for account, count, cents in result["accounts"]:
            print(f"{account}: {count} orders, {cents} cents")
        print(
            f"total: {result['orders']} orders, {result['total_cents']} cents; reconciled: {result['reconciled']}"
        )
        if not result["reconciled"]:
            raise SystemExit(1)


if __name__ == "__main__":
    main()
