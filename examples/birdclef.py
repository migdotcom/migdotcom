"""Illustrate multi-label distillation without audio, weights, or a GPU.

Optimize synthetic student logits and features directly. This is a loss
demonstration, not a reproduction of the BirdCLEF validation score.
"""
import math

TEACHER = [2.0, -1.5, 0.8]
LABELS = [1.0, 0.0, 1.0]
FEATURES = [1.0, -2.0, 0.5]
# Fixed example map from two student features to three teacher features.
PROJECTION = [[1.0, 0.0], [0.0, 1.0], [1.0, 0.25]]
T, LABEL_WEIGHT, FEATURE_WEIGHT = 2.0, 0.2, 0.5


def sigmoid(x):
    return 1 / (1 + math.exp(-x))


def softplus(x):
    return max(x, 0) + math.log1p(math.exp(-abs(x)))


def residuals(features):
    return [sum(a*b for a, b in zip(row, features)) - target
            for row, target in zip(PROJECTION, FEATURES)]


def losses(z, h):
    # Species can occur together, so each output is a Bernoulli variable.
    kl = sum(sigmoid(t / T) * (t - s) / T + softplus(s / T) - softplus(t / T)
             for t, s in zip(TEACHER, z)) / len(z)
    bce = sum(softplus(s) - y*s for s, y in zip(z, LABELS)) / len(z)
    mse = sum(r*r for r in residuals(h)) / len(FEATURES)
    return T*T*kl + LABEL_WEIGHT*bce + FEATURE_WEIGHT*mse, kl, bce, mse


def gradients(z, h):
    dz = [(T * (sigmoid(s/T) - sigmoid(t/T)) + LABEL_WEIGHT * (sigmoid(s)-y)) / len(z)
          for s, t, y in zip(z, TEACHER, LABELS)]
    errors = residuals(h)
    dh = [2 * FEATURE_WEIGHT * sum(a*b for a, b in zip(col, errors)) / len(errors)
          for col in zip(*PROJECTION)]
    return dz, dh


def main():
    z, h = [-1.0, 1.0, -0.5], [1.5, -1.0]
    before = losses(z, h)
    eps = 1e-5
    for vector, grad in zip((z, h), gradients(z, h)):
        for i, expected in enumerate(grad):
            original = vector[i]
            vector[i] = original + eps
            plus = losses(z, h)[0]
            vector[i] = original - eps
            minus = losses(z, h)[0]
            vector[i] = original
            assert abs((plus - minus) / (2*eps) - expected) < 1e-8

    assert abs(losses(TEACHER, h)[1]) < 1e-12
    for _ in range(200):
        dz, dh = gradients(z, h)
        z = [s - 0.15*g for s, g in zip(z, dz)]
        h = [s - 0.15*g for s, g in zip(h, dh)]
    after = losses(z, h)
    assert all(math.isfinite(a) and a < b for a, b in zip(after, before))
    print("          weighted        KL       BCE       MSE")
    for name, values in [("before", before), ("after ", after)]:
        print(name, " ".join(f"{x:9.5f}" for x in values))


if __name__ == "__main__":
    main()
