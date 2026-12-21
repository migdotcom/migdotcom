# Miguel Dominguez

**Computer Scientist · Senior Software Engineer · Distributed Systems & AI**

I lead teams that build and run data systems across North America and Europe. On our busiest days, those systems process billions of data changes.

Most of my work is in distributed systems, real-time data integration, and cloud architecture. My favorite part is sitting down with the people who know a problem best, figuring out what to build together, and seeing them use it.

I’m a scientist at heart. One question I’ve been exploring is how much a small model can learn from a much larger one. For BirdCLEF, that meant teaching a model to recognize wildlife sounds on a CPU. I’m also interested in reinforcement learning and making open-source AI more efficient to run.

**I want to spend my career building things that move humanity forward.**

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
