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

## When does overlap mislead?

Two leg boxes can overlap because of camera perspective. Conversely, a tracker can give two athletes the same ID and suppress a review worth having. [This evaluation](../examples/referee_eval.py) exercises the [public candidate detector](https://github.com/migdotcom/virtual-referee-assistant/blob/0b4422ce37740ce0ce660ffd40c9741145b59b21/vra/fouls/reaping.py) at its 0.15 overlap threshold. It does not run Falcon or judge whether a foul occurred.

Download `referee_eval.py` one directory above the same VRA checkout used for the review test. From that checkout:

```sh
PYTHONPATH=. uv run python ../referee_eval.py
```

Nine deliberately constructed cases ask **should a person inspect this frame?** The detector flagged three of six intended reviews, missed three, and flagged two of three cases that did not need review. One case was correctly skipped. The script names each miss and false alarm. These counts describe the chosen fixtures only, not real-match precision or recall.

### Score independently labeled frames

Have a reviewer mark frames for inspection without seeing the detector output. Use a held-out set of matches, freeze the threshold before testing, and include negative frames. Give every frame a unique ID across matches. Prepare two local CSVs:

- `labels.csv`: columns `frame,label,notes`. Label 1 means review needed; 0 means skip. Notes may be empty.
- `predictions.csv`: columns `frame,prediction`. Use 1 if the detector fired and 0 otherwise.

Run `python3 referee_eval.py labels.csv predictions.csv` using only the standard library. Frame IDs must match exactly after trimming. Duplicate IDs, missing frames and blank labels stop scoring. The report gives the confusion counts, precision, recall and individual errors. A missing denominator is reported as undefined. No match footage or individual annotations are included here.
