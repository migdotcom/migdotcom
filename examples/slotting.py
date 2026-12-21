"""Illustrative one-way distance units, not production measurements.

A single item is picked per trip. The alternative pays a one-time cost
to relocate both items. This is not the private optimizer or a route model.
"""

CURRENT = {"apple": 1, "banana": 5}
SWAP = {"apple": 5, "banana": 1}


def compare(orders):
    picks = list(orders)
    relocation = sum(abs(CURRENT[item] - SWAP[item]) for item in CURRENT)
    current = sum(CURRENT[item] for item in picks)
    swapped = sum(SWAP[item] for item in picks)
    return current, swapped, relocation


def report(label, orders):
    current, swapped, relocation = compare(orders)
    total = swapped + relocation
    # Keep the existing layout on a tie.
    winner = "swap" if total < current else "keep"
    print(f"{label}: current={current}, swap={swapped} + {relocation} relocation "
          f"= {total}; {winner}")
    return winner


if __name__ == "__main__":
    first = report("Apple-heavy", ["apple"] * 4 + ["banana"])
    second = report("Banana-heavy", ["banana"] * 4 + ["apple"])
    tie = report("Break-even", ["banana"] * 3 + ["apple"])
    assert (first, second, tie) == ("keep", "swap", "keep")
