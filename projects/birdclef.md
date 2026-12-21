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

## Train a small student on generated audio

**Does adding teacher information help under identical conditions?** This is a CPU experiment with generated tones, not a reproduction of the wildlife score. It needs no recordings or checkpoints. From the root of [the portfolio repository](https://github.com/migdotcom/migdotcom), in a fresh Python 3.12 environment:

```sh
python -m pip install torch==2.2.2 numpy==1.26.4
python examples/distill_cpu.py
```

[Read the training loop](../examples/distill_cpu.py). Each noisy clip contains a subset of three tones. A teacher with 32 hidden units trains on 192 clips, then freezes. Four students with eight hidden units start from identical weights, use the same clips and optimizer, and train for 100 updates each. All are scored on the same 256 separately generated clips, with a fixed 0.5 threshold per tone.

| Training signals | Held-out macro-F1 on synthetic tones |
| --- | ---: |
| Teacher | 0.9148 |
| Student: labels | 0.9104 |
| Student: labels + soft predictions | 0.8940 |
| Student: labels + feature matching | 0.8074 |
| Student: all three | 0.7985 |

**Labels alone won this run.** A smaller training loss does not guarantee better predictions on unseen clips. These are single-seed CPU results, not an estimate of performance on wildlife. Results may vary by backend.

All students use binary cross-entropy. The additional terms are Bernoulli KL at temperature 4 (scaled by T² and weighted 0.5) and feature MSE (weighted 0.3). The projection maps eight student features to the teacher’s 32 and is discarded at inference. The example uses compact spectral networks, not EfficientNet and HuBERT. The historical validation split and trained weights are not part of this exercise.
