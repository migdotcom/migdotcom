[← Miguel Dominguez](https://github.com/migdotcom) / Technical notes

# Virtual Referee Assistant

[Source](https://github.com/migdotcom/virtual-referee-assistant)

**What can an 82% confidence score publish?** Nothing on its own. In this synthetic example, two leg regions overlap, but the heel is obscured. The model’s proposed call stays in the queue until a referee signs a decision.

![Review architecture: candidate detection, retrieval, reasoning and human approval](../architecture/referee.svg)

[Full size](../architecture/referee.svg) · [Editable draw.io](../architecture/referee.drawio) · [Falcon and local Gemma visual guide](../diagrams/referee.svg)

## What runs where

Local development uses Falcon and Gemma via MLX. The cloud configuration pairs containerized Falcon with Gemini on Vertex AI. The video pipeline skips frames without a candidate and filters low-confidence drafts. Retrieval can return no citations. Overlapping boxes alone cannot establish a foul.

## Replay the review test

Download [referee.py](../examples/referee.py) alongside the [public VRA checkout](https://github.com/migdotcom/virtual-referee-assistant/tree/0b4422ce37740ce0ce660ffd40c9741145b59b21). From the root of that revision, with the example one directory above it:

```sh
PYTHONPATH=. uv run --extra hitl --with httpx python ../referee.py
```

The test submits synthetic drafts to the real review handler, using in-memory substitutes for storage and publication. It checks the review process, not model accuracy.

- **Reject:** The draft leaves the queue. The publisher receives nothing.
- **Approve or amend:** The draft leaves the queue. The publisher receives the verdict once.
- **Submit again:** The handler returns HTTP 404. This checks sequential retries, not concurrent delivery.

[Inspect the verdict rule](https://github.com/migdotcom/virtual-referee-assistant/blob/main/vra/report/schema.py) · [Trace the publish step](https://github.com/migdotcom/virtual-referee-assistant/blob/main/vra/hitl/server.py)
