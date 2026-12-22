"""Kata: percentiles and the tail effect. No dependencies. Run: python3 labs/day0/kata_percentiles.py

Learning goals
1. Compute P50/P90/P95/P99 two ways and see that definitions differ on small samples.
2. See why the average hides slow requests.
3. See the tail effect: a 1% slow rate hits about 9.6% of pages that make 10 calls.

Exercise: after the output, replace TIMINGS with 10 real timings from your gateway (LL-GW-001 AT-8).
"""
import math
import random

TIMINGS = [0.8, 0.9, 0.9, 1.0, 1.0, 1.1, 1.2, 1.3, 4.0, 9.0]  # seconds


def percentile_nearest_rank(values, p):
    """Smallest value such that at least p% of values are <= it."""
    if not values:
        raise ValueError("values must not be empty")
    ordered = sorted(values)
    rank = max(math.ceil(p / 100 * len(ordered)), 1)
    return ordered[rank - 1]


def percentile_interpolated(values, p):
    """Linear interpolation between neighbours (the common 'numpy default' method)."""
    if not values:
        raise ValueError("values must not be empty")
    ordered = sorted(values)
    pos = p / 100 * (len(ordered) - 1)
    lower = math.floor(pos)
    upper = math.ceil(pos)
    if lower == upper:
        return ordered[lower]
    return ordered[lower] + (ordered[upper] - ordered[lower]) * (pos - lower)


def tail_effect(slow_rate=0.01, calls_per_page=10, pages=100_000, seed=7):
    rng = random.Random(seed)
    hit = sum(
        any(rng.random() < slow_rate for _ in range(calls_per_page)) for _ in range(pages)
    )
    return hit / pages


def main():
    avg = sum(TIMINGS) / len(TIMINGS)
    print(f"n = {len(TIMINGS)} samples: {TIMINGS}")
    print(f"average            : {avg:.2f} s  (pulled up by two slow requests)")
    print(f"{'percentile':<12}{'nearest-rank':>14}{'interpolated':>14}")
    for p in (50, 90, 95, 99):
        nr = percentile_nearest_rank(TIMINGS, p)
        ip = percentile_interpolated(TIMINGS, p)
        print(f"P{p:<11}{nr:>14.2f}{ip:>14.2f}")
    print("Notice: with only 10 samples P95 and P99 are just the slowest value or two.")
    print("Rule of thumb: you need many samples before quoting P95/P99.\n")

    theory = 1 - 0.99**10
    sim = tail_effect()
    print("Tail effect: 1% of calls are slow; a page makes 10 calls.")
    print(f"  theory     : {theory:.3%} of pages hit at least one slow call")
    print(f"  simulation : {sim:.3%}")


if __name__ == "__main__":
    main()
