# Replay Lab · Four orders, five deliveries

**What happens if a worker commits an order and crashes before acknowledging it?** The source still reports four orders outstanding, even though one is already in the account totals. Without a duplicate check, a retry would credit Alice another $12.

## Run locally

[Download replay.py](https://raw.githubusercontent.com/migdotcom/migdotcom/main/projects/replay-lab/replay.py). Python 3.10+ and its standard library are enough. No accounts, containers or cloud credentials required.

```sh
python3 replay.py
python3 replay.py --no-crash
```

With the crash enabled, expect:

```text
lag: 4 -> 4 after crash -> 0 after completion
sink orders after crash: 1
duplicate deliveries: 1
alice: 2 orders, 1500 cents
bob: 2 orders, 1200 cents
total: 4 orders, 2700 cents; reconciled: True
```

Without the crash there are zero redeliveries. The final totals must match. Run `python3 -m unittest -v` with [test_replay.py](test_replay.py) in the same directory to check both paths.

## Why the second delivery is safe

1. A local HTTP service stores synthetic orders and acknowledgements in a SQLite database. Lag counts unacknowledged orders.
2. A worker writes to a different database. It inserts the order ID and updates the account balance **in the same transaction**. A repeated ID increments a diagnostic counter instead.
3. The first worker exits abruptly after its transaction commits but before it sends an acknowledgement. The replacement receives the same order, skips the credit and acknowledges it.
4. The demo compares the exact set of applied IDs, per-account counts and amounts against the source. It exits unsuccessfully on any mismatch or remaining lag.

This demonstrates at-least-once delivery with an idempotent database update. It assumes stable IDs and immutable orders. It does not protect external side effects such as emails or payments. A real service would need a retention policy for the growing ID table, authentication, backoff and coordination between workers. This single-consumer lab uses loopback and temporary storage. It restarts the worker, not the stream service.
