"""Offline review-gate smoke test. Run from the public VRA checkout.

Exercises the real /api/validate handler. Synthetic drafts replace model
inference, and in-memory substitutes replace storage and publication.
"""
from unittest.mock import patch

from fastapi.testclient import TestClient
from vra.events import publisher
from vra.hitl import server, store
from vra.report.schema import FoulDraft, FoulType


def main():
    example = FoulDraft(
        foul_type=FoulType.REAPING, frame_index=10, timestamp_s=3.3,
        limb_state="Two leg regions overlap. The heel is obscured.",
        rationale="Synthetic evidence for the review test.", confidence=0.82,
    )
    pending = {}
    published = []

    def finish(key, call):
        pending.pop(key)

    def capture(call):
        published.append(call.verdict.value)

    with (
        patch.object(store, "load_draft", pending.get),
        patch.object(store, "mark_validated", finish),
        patch.object(publisher, "publish_call", capture),
        TestClient(server._build_app()) as client,
    ):
        for verdict in ("rejected", "approved", "amended"):
            pending["demo"] = example
            form = dict(draft_id="demo", verdict=verdict, ref_id="DEMO",
                        ref_signature="MD", ref_note="Test case")
            response = client.post("/api/validate", data=form)
            assert response.status_code == 200
            actionable = response.json()["actionable"]
            assert actionable == (verdict != "rejected")
            assert "demo" not in pending
            assert client.post("/api/validate", data=form).status_code == 404
            print(verdict, "actionable:", actionable, "replay: 404")
        assert published == ["approved", "amended"]
        print("Publisher received:", published)


if __name__ == "__main__":
    main()
