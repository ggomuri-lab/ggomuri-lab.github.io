"""Illustration with synthetic data: long-only weights that sum to one, by projected gradient descent.

A small tracking error does not show that the weights are the fund's real holdings.
"""


def simplex(values: list[float]) -> list[float]:
    ordered = sorted(values, reverse=True)
    total, shift = 0.0, 0.0
    for i, value in enumerate(ordered, 1):
        total += value
        if value - (total - 1) / i > 0:
            shift = (total - 1) / i
    return [max(v - shift, 0.0) for v in values]


def estimate(assets: list[list[float]], fund: list[float], steps: int = 3000) -> list[float]:
    """assets[i][t] is asset i's return in period t."""
    n = len(assets)
    rate = 1.0 / sum(x * x for series in assets for x in series)
    weights = [1.0 / n] * n
    for _ in range(steps):
        error = [sum(w * a[t] for w, a in zip(weights, assets)) - fund[t] for t in range(len(fund))]
        weights = simplex([w - rate * sum(a[t] * error[t] for t in range(len(fund))) for w, a in zip(weights, assets)])
    return weights
