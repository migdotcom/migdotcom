[← Miguel Dominguez](https://github.com/migdotcom) / Technical notes

# Virtual Referee Assistant

[Watch the 30-second review walkthrough (MP4)](https://raw.githubusercontent.com/migdotcom/migdotcom/main/projects/review.mp4) · [Source](https://github.com/migdotcom/virtual-referee-assistant)

**What can an 82% confidence score publish?** Nothing on its own. The video uses screenshots of the public console processing synthetic drafts. Local substitutes stand in for Cloud Storage and Pub/Sub. It tests the human decision path, not live model inference or real-world accuracy.

![Review architecture: candidate detection, retrieval, reasoning and human approval](../architecture/referee.svg)

[Full size](../architecture/referee.svg) · [Editable draw.io](../architecture/referee.drawio) · [Falcon and local Gemma visual guide](../diagrams/referee.svg)

## What runs where

Local development uses Falcon and Gemma via MLX. The cloud configuration pairs containerized Falcon with Gemini on Vertex AI. The video pipeline skips frames without a candidate and filters low-confidence drafts. Retrieval can return no citations. Overlapping boxes alone cannot establish a foul.

## Replay the review test

Download [referee.py](../examples/referee.py) alongside the [public VRA checkout](https://github.com/migdotcom/virtual-referee-assistant/tree/0b4422ce37740ce0ce660ffd40c9741145b59b21). From the root of that revision, with the example one directory above it:

```sh
PYTHONPATH=. uv run --extra hitl --with httpx python ../referee.py
```

The handler accepts each signed review. Rejection produces no event. Approval and amendment each reach the recording publisher once. A second submission after a draft leaves the queue returns HTTP 404. This checks sequential retries, not concurrent delivery guarantees.

**Make the call · 30-second walkthrough**

Synthetic example, not live inference. At 00:18 the system flags possible knee reaping. The camera angle obscures the foot. Even with a high confidence score, the draft stays in the referee queue. Choose a verdict to see what happens.

<details>
<summary>Reject · the evidence is inconclusive</summary>

The review is recorded and the draft leaves the queue. No call goes to the coaches. A rejected call and a pending draft both stay off the event bus, but only one still needs review.

</details>

<details>
<summary>Amend · a second angle confirms the foul but identifies the other athlete</summary>

The referee signs the call with a correction note. The amended verdict and note travel with the original draft so consumers can see what changed.

</details>

<details>
<summary>Approve · a second angle confirms the original call</summary>

The signed call goes to the publisher. The model's confidence alone never triggers publication.

</details>

[Inspect the verdict rule](https://github.com/migdotcom/virtual-referee-assistant/blob/main/vra/report/schema.py) · [Trace the publish step](https://github.com/migdotcom/virtual-referee-assistant/blob/main/vra/hitl/server.py)
