"""Unit 5 exercise: the law of large numbers and the central limit theorem.

Fill in every function marked TODO, then run:
    python exercises/05_law_of_large_numbers_and_clt.py
Lesson: lessons/05-law-of-large-numbers-and-clt.md
"""
import math

import numpy as np


def sample_means(draw, n, reps, seed=0):
    """Return `reps` sample means, each of n draws. `draw(rng, size)` returns random values."""
    rng = np.random.default_rng(seed)
    # SOLUTION
    return draw(rng, (reps, n)).mean(axis=1)
    # END SOLUTION


def standard_error(sigma, n):
    """Standard deviation of the sample mean."""
    # SOLUTION
    return sigma / math.sqrt(n)
    # END SOLUTION


def p_mean_above(threshold, mu, sigma, n):
    """CLT approximation of P(sample mean of n > threshold)."""
    # SOLUTION
    z = (threshold - mu) / standard_error(sigma, n)
    return 0.5 * (1 - math.erf(z / math.sqrt(2)))
    # END SOLUTION


def check():
    expo = lambda rng, size: rng.exponential(1.0, size)  # mean 1, sd 1
    m = sample_means(expo, 30, 20_000)
    assert abs(m.mean() - 1) < 0.01
    assert abs(m.std() - standard_error(1, 30)) < 0.01
    within = np.mean(np.abs(m - 1) < 1.96 * standard_error(1, 30))
    assert abs(within - 0.95) < 0.02, within
    # Login times: mean 2.0 s, sd 1.5 s. Chance an average of 100 logins exceeds 2.3 s?
    assert abs(p_mean_above(2.3, 2.0, 1.5, 100) - 0.02275) < 1e-4
    print("All checks passed")


if __name__ == "__main__":
    check()
