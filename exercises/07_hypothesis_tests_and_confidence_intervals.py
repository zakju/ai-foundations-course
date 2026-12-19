"""Unit 7 exercise: hypothesis tests and confidence intervals.

Fill in every function marked TODO, then run:
    python exercises/07_hypothesis_tests_and_confidence_intervals.py
Lesson: lessons/07-hypothesis-tests-and-confidence-intervals.md
"""
import math

import numpy as np


def phi(z):
    return 0.5 * (1 + math.erf(z / math.sqrt(2)))


def z_test(xbar, mu0, sigma, n, two_sided=True):
    """Return (z, p_value) for H0: mu = mu0 with known sigma."""
    raise NotImplementedError("TODO")


def z_interval(xbar, sigma, n, z_crit=1.96):
    """(low, high) confidence interval for mu with known sigma."""
    raise NotImplementedError("TODO")


def bootstrap_interval(data, stat=np.mean, reps=5000, level=0.95, seed=0):
    """Percentile bootstrap interval: resample with replacement, take the middle `level`
    of the resampled statistics."""
    rng = np.random.default_rng(seed)
    data = np.asarray(data)
    raise NotImplementedError("TODO")


def coverage(mu, sigma, n, reps=4000, seed=1):
    """Share of z intervals from simulated samples that contain the true mu."""
    rng = np.random.default_rng(seed)
    raise NotImplementedError("TODO")


def check():
    z, p = z_test(104.6, 100, 20, 100)
    assert abs(z - 2.3) < 1e-9 and abs(p - 0.02145) < 1e-4
    _, p1 = z_test(104.6, 100, 20, 100, two_sided=False)
    assert abs(p1 - p / 2) < 1e-12
    lo, hi = z_interval(50, 10, 25)
    assert abs(lo - 46.08) < 1e-9 and abs(hi - 53.92) < 1e-9
    assert abs(coverage(10, 2, 25) - 0.95) < 0.015
    data = np.random.default_rng(2).exponential(2.0, 400)
    blo, bhi = bootstrap_interval(data)
    assert blo < data.mean() < bhi and 0.2 < bhi - blo < 0.6
    print("All checks passed")


if __name__ == "__main__":
    check()
