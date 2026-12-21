[← Miguel Dominguez](https://github.com/migdotcom) / Technical notes

# BirdCLEF+ 2026

Multiple species can call in one five-second recording. I wanted to keep the benefit of a waveform model during training without having to run it on every CPU request.

![BirdCLEF+ 2026 technical architecture](../architecture/birdclef.svg)

[Full size](../architecture/birdclef.svg) · [Editable draw.io](../architecture/birdclef.drawio) · [Original visual guide](../diagrams/birdclef.svg)

## What the numbers mean

The teacher scored **0.574494 macro-F1** and the student **0.533704** on internal validation. Dividing the second by the first gives 92.9% retention, not 92.9% accuracy. The student used about 23 times fewer parameters in reconstructed models. Neither the internal score nor the separate CPU smoke test measures live performance.

[Evaluation notes and limitations](https://github.com/migdotcom/birdclef-2026#results) · [Run the public baseline](https://github.com/migdotcom/birdclef-2026#run-a-cpu-smoke-test)

## Try the training objective

[Download the example](../examples/birdclef.py) and run `python3 birdclef.py`. It uses only the standard library. It optimizes synthetic scores and feature vectors directly, not a network checkpoint.

- **Labels:** binary cross-entropy allows more than one species to be present.
- **Soft targets:** temperature-scaled Bernoulli KL divergence compares the student and teacher one species at a time.
- **Feature matching:** a projection puts student features into the teacher’s space before mean squared error is measured.

The script checks the gradients numerically before optimizing. The weighted loss falls from 1.20299 to 0.04755 on the example. This tests the math, not the 234-species result. The complete experiment changed more than one training condition, so the effect of distillation alone is still an open question.
