# Miguel Dominguez

I build AI systems in Python and deploy them on Google Cloud. Two questions drive my work: how small can the model be, and what evidence does a person need to trust its output?

## Selected projects

### [Virtual Referee Assistant](https://github.com/migdotcom/virtual-referee-assistant)
A jiu-jitsu referee needs more than a foul prediction. The assistant pairs an annotated video frame with an IBJJF rule citation and a confidence estimate. A human referee reviews the call before the system publishes it through Google Cloud Pub/Sub.

[![Virtual Referee Assistant architecture](https://raw.githubusercontent.com/migdotcom/migdotcom/e1c9c465ab4c1c7797cebc845d53267b58a8e698/diagrams/referee.svg)](https://github.com/migdotcom/migdotcom/blob/main/diagrams/referee.drawio)

[Editable draw.io source](https://github.com/migdotcom/migdotcom/blob/main/diagrams/referee.drawio)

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

### [BirdCLEF+ 2026](https://github.com/migdotcom/birdclef-2026)
Several animals can call at once in a five-second recording. I distilled a larger audio classifier into an EfficientNet-B0 model that runs on CPU and retains **92.9% of the teacher’s internal validation macro-F1** across a task with 234 target species.

[![BirdCLEF+ 2026 architecture](https://raw.githubusercontent.com/migdotcom/migdotcom/e1c9c465ab4c1c7797cebc845d53267b58a8e698/diagrams/birdclef.svg)](https://github.com/migdotcom/migdotcom/blob/main/diagrams/birdclef.drawio)

[Editable draw.io source](https://github.com/migdotcom/migdotcom/blob/main/diagrams/birdclef.drawio)

The student has about **23× fewer parameters**. HuBERT is used in training, not in the serving container.

### Warehouse slotting optimizer

**Which products should move, where should they go, and how much picking time could that save?**

In an empty warehouse, the engine assigns products to suitable slots. In a working warehouse, it looks for changes worth making. Suppose tape and boxes often appear on the same order. Putting them closer together sounds useful, but it might also make other orders slower.

[![Warehouse slotting optimizer architecture](https://raw.githubusercontent.com/migdotcom/migdotcom/main/diagrams/warehouse.svg?v=decision4)](https://github.com/migdotcom/migdotcom/blob/main/diagrams/warehouse.drawio)

[Editable draw.io source](https://github.com/migdotcom/migdotcom/blob/main/diagrams/warehouse.drawio)

The ranking picks changes to test. The simulation checks whether they help across the whole set of orders. For example, if a change saves 6 seconds per order across 1,200 orders a day, that adds up to **2 hours of estimated daily picking time**. The team still decides whether the savings justify the work of relocating stock.

*Illustrative figures, not production results. Without order history, the engine can suggest moves but cannot estimate savings.*

## How I coordinate engineering work

I use OpenClaw to coordinate one to three coding agents in separate Git worktrees. Coder 1 and Coder 2 work in parallel or challenge each other’s implementation. Coder 3 handles UI. Foreman Jacques integrates the changes and checks them against my acceptance scenario.

[![OpenClaw engineering workflow architecture](https://raw.githubusercontent.com/migdotcom/migdotcom/e1c9c465ab4c1c7797cebc845d53267b58a8e698/diagrams/openclaw.svg)](https://github.com/migdotcom/migdotcom/blob/main/diagrams/openclaw.drawio)

[Editable draw.io source](https://github.com/migdotcom/migdotcom/blob/main/diagrams/openclaw.drawio)
