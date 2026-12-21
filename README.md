# Miguel Dominguez

**Cloud & data engineering · AWS · Google Cloud (GCP) · Microsoft Azure**

I work on data synchronization across cloud systems. The question I care about most is what happens when a transfer stops halfway through: how do we resume it, and how do we know the destination is correct?

I also build and test machine learning systems in Python, from wildlife audio classifiers to tools that help a referee review video evidence.

## Selected projects

[Virtual Referee](https://github.com/migdotcom/migdotcom/blob/main/projects/referee.md) · [BirdCLEF](https://github.com/migdotcom/migdotcom/blob/main/projects/birdclef.md) · [Warehouse](https://github.com/migdotcom/migdotcom/blob/main/projects/warehouse.md) · [OpenClaw](https://github.com/migdotcom/migdotcom/blob/main/projects/openclaw.md)

### [Virtual Referee Assistant](https://github.com/migdotcom/migdotcom/blob/main/projects/referee.md)
A jiu-jitsu referee reviews video evidence and rules before a call can reach coaches. I tested what happens when the referee rejects, approves, amends or resubmits a decision.

[Architecture](https://github.com/migdotcom/migdotcom/blob/main/architecture/referee.svg) · [30-second walkthrough (MP4)](https://raw.githubusercontent.com/migdotcom/migdotcom/main/projects/review.mp4) · [Code](https://github.com/migdotcom/virtual-referee-assistant)

### [BirdCLEF+ 2026](https://github.com/migdotcom/migdotcom/blob/main/projects/birdclef.md)
I distilled a wildlife audio classifier into a smaller model for CPU inference. The student retained **92.9% of the teacher’s internal validation macro-F1**. The public repo contains the earlier baseline.

[Architecture](https://github.com/migdotcom/migdotcom/blob/main/architecture/birdclef.svg) · [Distillation example](https://github.com/migdotcom/migdotcom/blob/main/examples/birdclef.py) · [Baseline and results](https://github.com/migdotcom/birdclef-2026)

### [Warehouse slotting optimizer](https://github.com/migdotcom/migdotcom/blob/main/projects/warehouse.md)
I compare product placements by simulating the same orders under different layouts. The engine is private; the public example shows when relocating stock stops paying off.

[Architecture](https://github.com/migdotcom/migdotcom/blob/main/architecture/warehouse.svg) · [Synthetic benchmark](https://github.com/migdotcom/migdotcom/blob/main/examples/slotting.py)

### [Engineering with OpenClaw](https://github.com/migdotcom/migdotcom/blob/main/projects/openclaw.md)
I define the acceptance scenario and coordinate one to three coding agents through a lead agent. The case study shows how review caught a mismatch that passing tests missed.

[Architecture](https://github.com/migdotcom/migdotcom/blob/main/architecture/openclaw.svg) · [Review example](https://github.com/migdotcom/migdotcom/blob/main/projects/openclaw.md#what-passing-tests-missed)

## Visual guides

<details>
<summary>Virtual Referee · Falcon Perception, rule retrieval and human review</summary>

![Virtual Referee architecture](https://raw.githubusercontent.com/migdotcom/migdotcom/main/diagrams/referee.svg?v=review21)

</details>

<details>
<summary>BirdCLEF · Teacher, student and knowledge distillation</summary>

![BirdCLEF architecture](https://raw.githubusercontent.com/migdotcom/migdotcom/main/diagrams/birdclef.svg?v=review21)

</details>

<details>
<summary>Warehouse · Product embeddings and neural scoring</summary>

![Warehouse overview](https://raw.githubusercontent.com/migdotcom/migdotcom/main/diagrams/warehouse.svg?v=ml5)

</details>

<details>
<summary>OpenClaw · Parallel work, adversarial review and acceptance</summary>

![OpenClaw workflow](https://raw.githubusercontent.com/migdotcom/migdotcom/main/diagrams/openclaw.svg)

</details>
