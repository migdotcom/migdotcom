# Miguel Dominguez

I build AI systems in Python and deploy them on Google Cloud. Two questions drive my work: how small can the model be, and what evidence does a person need to trust its output?

## Selected projects

### [Virtual Referee Assistant](https://github.com/migdotcom/virtual-referee-assistant)
A jiu-jitsu referee needs more than a foul prediction. The assistant pairs an annotated video frame with an IBJJF rule citation and a confidence estimate. A human referee reviews the call before the system publishes it through Google Cloud Pub/Sub.

```mermaid
flowchart TD
    A[Match footage] --> B[Falcon tracking]
    B --> C[Gemma reasoning + rule retrieval]
    C --> D{Referee reviews evidence}
    D -->|Reject| E[Record review only]
    D -->|Approve or amend| F[Signed call to Pub/Sub]
```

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

```mermaid
flowchart TD
    A[Spectrogram] --> B[EfficientNet-B3 + HuBERT teacher]
    C[Waveform] --> B
    B -->|Scores and features| D[EfficientNet-B0 student]
    E[Training labels] --> D
    D --> F[CPU serving target]
    G[New spectrogram] --> F
```

The student has about **23× fewer parameters**. HuBERT is used in training, not in the serving container.

## How I coordinate engineering work

I use OpenClaw to coordinate coding agents in separate Git worktrees, review their changes, and verify the combined result against a user scenario.

```mermaid
flowchart LR
    A[Acceptance scenario] --> B[Isolated Git worktrees]
    B --> C[Review changes]
    C --> D{Integration checks}
    D -->|Fail| B
    D -->|Pass| E[Demo for acceptance]
```
