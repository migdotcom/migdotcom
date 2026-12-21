# Miguel Dominguez

**Cloud and data engineering · Systems integration · Applied machine learning**

I’m a senior software engineer working across **AWS, Google Cloud (GCP) and Microsoft Azure**. I learned system design on an integrations and data pipelines team. Today I lead teams that build and operate data platforms for real-time integration and event streaming.

When a pipeline stops halfway through, how do we know what arrived and how do we recover? Try [Replay Lab](https://github.com/migdotcom/migdotcom/tree/main/projects/replay-lab) — my local demo crashes a worker after it saves an order but before it acknowledges receipt. The retry makes five deliveries for four orders. The total stays at **$27.00**.

## Selected projects

[Virtual Referee](#user-content-virtual-referee-assistant) · [BirdCLEF](#user-content-birdclef-2026) · [Warehouse](#user-content-warehouse-slotting-optimizer) · [OpenClaw](#user-content-engineering-with-openclaw)

### Virtual Referee Assistant

A jiu-jitsu referee reviews video evidence and rules before a call can reach coaches. I tested what happens when the referee rejects, approves, amends or resubmits a decision.

[Technical notes](https://github.com/migdotcom/migdotcom/blob/main/projects/referee.md) · [Detector failure cases](https://github.com/migdotcom/migdotcom/blob/main/projects/referee.md#when-does-overlap-mislead) · [Code](https://github.com/migdotcom/virtual-referee-assistant)

<p align="center">
  <a href="https://raw.githubusercontent.com/migdotcom/migdotcom/main/diagrams/referee.svg?v=review21"><img src="https://raw.githubusercontent.com/migdotcom/migdotcom/main/diagrams/referee.svg?v=review21" width="720" alt="Virtual Referee Assistant: Falcon perception, rule retrieval and human review"></a>
</p>

<p align="center">
  <a href="https://raw.githubusercontent.com/migdotcom/migdotcom/main/architecture/referee.svg"><img src="https://raw.githubusercontent.com/migdotcom/migdotcom/main/architecture/referee.svg" width="720" alt="Virtual Referee Assistant technical architecture"></a>
</p>

### BirdCLEF+ 2026

I distilled a wildlife audio classifier into a smaller model for CPU inference. The student retained **92.9% of the teacher’s internal validation macro-F1**. The public repo contains the earlier baseline.

[Technical notes](https://github.com/migdotcom/migdotcom/blob/main/projects/birdclef.md) · [Run the CPU comparison](https://github.com/migdotcom/migdotcom/blob/main/projects/birdclef.md#train-a-small-student-on-generated-audio) · [Baseline and results](https://github.com/migdotcom/birdclef-2026)

<p align="center">
  <a href="https://raw.githubusercontent.com/migdotcom/migdotcom/main/diagrams/birdclef.svg?v=review21"><img src="https://raw.githubusercontent.com/migdotcom/migdotcom/main/diagrams/birdclef.svg?v=review21" width="720" alt="BirdCLEF+ 2026: Teacher and student networks with three distillation losses"></a>
</p>

<p align="center">
  <a href="https://raw.githubusercontent.com/migdotcom/migdotcom/main/architecture/birdclef.svg"><img src="https://raw.githubusercontent.com/migdotcom/migdotcom/main/architecture/birdclef.svg" width="720" alt="BirdCLEF+ 2026 technical architecture"></a>
</p>

### Warehouse slotting optimizer

I compare product placements by simulating the same orders under different layouts. The engine is private; the public example shows when relocating stock stops paying off.

[Technical notes](https://github.com/migdotcom/migdotcom/blob/main/projects/warehouse.md) · [Synthetic benchmark](https://github.com/migdotcom/migdotcom/blob/main/examples/slotting.py)

![Warehouse slotting optimizer: Product embeddings and neural scoring](https://raw.githubusercontent.com/migdotcom/migdotcom/main/diagrams/warehouse.svg?v=ml5)

![Warehouse slotting optimizer technical architecture](https://raw.githubusercontent.com/migdotcom/migdotcom/main/architecture/warehouse.svg)

### Engineering with OpenClaw

I define the acceptance scenario and coordinate one to three coding agents through a lead agent. The case study shows how review caught a mismatch that passing tests missed.

[Technical notes](https://github.com/migdotcom/migdotcom/blob/main/projects/openclaw.md) · [Review example](https://github.com/migdotcom/migdotcom/blob/main/projects/openclaw.md#what-passing-tests-missed)

![Engineering with OpenClaw: Parallel work, adversarial review and acceptance](https://raw.githubusercontent.com/migdotcom/migdotcom/main/diagrams/openclaw.svg)

![Engineering with OpenClaw technical architecture](https://raw.githubusercontent.com/migdotcom/migdotcom/main/architecture/openclaw.svg)
