"""Unit 3 exercise: random variables, expected value and variance.

Fill in every function marked TODO, then run:
    python exercises/03_random_variables.py
Lesson: lessons/03-random-variables.md
"""
import numpy as np


def expected_value(pmf):
    """E[X] for a PMF given as {value: probability}."""
    # SOLUTION
    return sum(x * p for x, p in pmf.items())
    # END SOLUTION


def variance(pmf):
    """Var(X) = E[X^2] - E[X]^2."""
    # SOLUTION
    m = expected_value(pmf)
    return sum(x * x * p for x, p in pmf.items()) - m * m
    # END SOLUTION


def two_dice_pmf():
    """PMF of the sum of two fair dice, as {sum: probability}."""
    # SOLUTION
    pmf = {}
    for a in range(1, 7):
        for b in range(1, 7):
            pmf[a + b] = pmf.get(a + b, 0) + 1 / 36
    return pmf
    # END SOLUTION


def continuous_mean(pdf, lo, hi, n=200_001):
    """E[X] = integral of x f(x) dx over [lo, hi], approximated with np.trapezoid."""
    # SOLUTION
    x = np.linspace(lo, hi, n)
    return float(np.trapezoid(x * pdf(x), x))
    # END SOLUTION


def check():
    die = {k: 1 / 6 for k in range(1, 7)}
    assert abs(expected_value(die) - 3.5) < 1e-12
    assert abs(variance(die) - 35 / 12) < 1e-12
    s = two_dice_pmf()
    assert abs(sum(s.values()) - 1) < 1e-12 and abs(s[7] - 6 / 36) < 1e-12
    assert abs(expected_value(s) - 7) < 1e-12 and abs(variance(s) - 35 / 6) < 1e-9
    lam = 2.0
    m = continuous_mean(lambda x: lam * np.exp(-lam * x), 0, 50)
    assert abs(m - 1 / lam) < 1e-4, m
    rolls = np.random.default_rng(0).integers(1, 7, size=(100_000, 2)).sum(axis=1)
    assert abs(rolls.var() - variance(s)) < 0.1
    print("All checks passed")


if __name__ == "__main__":
    check()
