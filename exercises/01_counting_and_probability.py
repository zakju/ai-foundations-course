"""Unit 1 exercise: counting and probability.

Fill in every function marked TODO, then run:
    python exercises/01_counting_and_probability.py
Lesson: lessons/01-counting-and-probability.md
"""
import math
import random


def permutations(n, k):
    """Ordered arrangements of k items chosen from n (no repeats). Use factorials."""
    raise NotImplementedError("TODO")


def n_choose_k(n, k):
    """Unordered selections of k items from n. Use factorials, not math.comb."""
    raise NotImplementedError("TODO")


def keyspace(alphabet_size, length):
    """Number of possible passwords of exactly `length` characters (repeats allowed)."""
    raise NotImplementedError("TODO")


def p_shared_birthday(n, days=365):
    """Exact probability that at least two of n people share a birthday.
    Hint: use the complement, P(all different)."""
    raise NotImplementedError("TODO")


def simulate_shared_birthday(n, trials=20_000, seed=0, days=365):
    """Estimate the same probability by simulation: the share of trials with a repeat."""
    rng = random.Random(seed)
    raise NotImplementedError("TODO")


def check():
    assert permutations(5, 2) == 20
    assert n_choose_k(52, 5) == math.comb(52, 5) == 2_598_960
    assert n_choose_k(10, 0) == 1
    assert keyspace(26, 8) == 208_827_064_576
    assert abs(p_shared_birthday(23) - 0.5073) < 1e-3
    assert p_shared_birthday(1) == 0
    assert abs(simulate_shared_birthday(23) - p_shared_birthday(23)) < 0.02
    print("All checks passed")


if __name__ == "__main__":
    check()
