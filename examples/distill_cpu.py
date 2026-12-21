"""Distill a small multi-label audio model on generated chords, not BirdCLEF data."""

import copy
import torch
from torch import nn
import torch.nn.functional as F


def chords(count, seed):
    """Each bit indicates a tone. One clip can contain several tones or none."""
    rng = torch.Generator().manual_seed(seed)
    labels = torch.randint(2, (count, 3), generator=rng).float()
    phase = torch.rand(count, 3, 1, generator=rng) * (2 * torch.pi)
    cycles = torch.tensor([5, 12, 25])[:, None] * torch.arange(128) / 128
    tones = torch.sin(2 * torch.pi * cycles + phase)
    wave = (labels[:, :, None] * tones).sum(1)
    wave += 1.8 * torch.randn(count, 128, generator=rng)
    spectrum = torch.fft.rfft(wave).abs() / 64
    return spectrum, labels


def soft_loss(student, teacher, temperature=4.0):
    """Mean per-label Bernoulli KL(teacher || student), with T² scaling."""
    s, t = student / temperature, teacher / temperature
    p = t.sigmoid()
    # Cross entropy minus teacher entropy, evaluated in logit space.
    return temperature**2 * (p * (t - s) + F.softplus(s) - F.softplus(t)).mean()


def network(width):
    return nn.Sequential(nn.Linear(65, width), nn.ReLU(), nn.Linear(width, 3))


@torch.no_grad()
def macro_f1(model, x, y):
    pred = model(x) >= 0
    hits = (pred * y).sum(0)
    return (2 * hits / (pred.sum(0) + y.sum(0)).clamp_min(1)).mean().item()


def main():
    torch.manual_seed(17)
    torch.set_num_threads(1)
    x, y = chords(192, 1)
    test = chords(256, 2)
    teacher = network(32)
    opt = torch.optim.Adam(teacher.parameters(), lr=0.02)
    for _ in range(100):
        opt.zero_grad()
        F.binary_cross_entropy_with_logits(teacher(x), y).backward()
        opt.step()

    teacher.eval().requires_grad_(False)
    features = teacher[:2](x)
    logits = teacher[2](features)
    assert abs(soft_loss(logits, logits).item()) < 1e-6
    initial = network(8)
    projector = nn.Linear(8, 32)
    print("Synthetic tones only | held-out macro-F1, threshold 0.5")
    print(f"teacher        {macro_f1(teacher, *test):.4f}")
    for name, kl, mse in [
        ("labels", 0, 0),
        ("labels + KL", 0.5, 0),
        ("labels + MSE", 0, 0.3),
        ("all three", 0.5, 0.3),
    ]:
        model = copy.deepcopy(initial)
        project = copy.deepcopy(projector)
        opt = torch.optim.Adam([*model.parameters(), *project.parameters()], lr=0.02)
        for step in range(100):
            opt.zero_grad()
            hidden = model[:2](x)
            scores = model[2](hidden)
            loss = F.binary_cross_entropy_with_logits(scores, y)
            if kl:
                loss = loss + kl * soft_loss(scores, logits)
            if mse:
                loss = loss + mse * F.mse_loss(project(hidden), features)
            if step == 0:
                start = loss.item()
            loss.backward()
            opt.step()
        assert torch.isfinite(loss) and loss.item() < start
        assert (project.weight.grad is not None) == bool(mse)
        # Only the student is used at inference, never the teacher or projector.
        print(f"{name:14} {macro_f1(model, *test):.4f}")


if __name__ == "__main__":
    main()
