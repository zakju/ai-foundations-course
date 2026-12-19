"""Unit 6 exercise: maximum likelihood estimation.

Fill in every function marked TODO, then run:
    python exercises/06_maximum_likelihood.py
Lesson: lessons/06-maximum-likelihood.md
"""
import numpy as np


def bernoulli_log_likelihood(p, data):
    """Log-likelihood of p for 0/1 data."""
    raise NotImplementedError("TODO")


def grid_mle(log_likelihood, data, grid):
    """The grid value with the highest log-likelihood."""
    raise NotImplementedError("TODO")


def bernoulli_mle(data):
    """Closed form."""
    raise NotImplementedError("TODO")


def exponential_mle(data):
    """Rate lambda that maximizes the exponential likelihood (closed form)."""
    raise NotImplementedError("TODO")


def normal_mle(data):
    """(mu, sigma) maximum likelihood estimates. Note: sigma divides by n, not n - 1."""
    raise NotImplementedError("TODO")


def check():
    flips = [1] * 7 + [0] * 3
    assert bernoulli_mle(flips) == 0.7
    grid = np.linspace(0.01, 0.99, 99)
    assert abs(grid_mle(bernoulli_log_likelihood, flips, grid) - 0.7) < 1e-9
    rng = np.random.default_rng(0)
    waits = rng.exponential(1 / 3.0, 50_000)  # rate 3 per second
    assert abs(exponential_mle(waits) - 3.0) < 0.05
    x = rng.normal(5, 2, 50_000)
    mu, sigma = normal_mle(x)
    assert abs(mu - 5) < 0.05 and abs(sigma - 2) < 0.05
    assert abs(sigma - np.std(x)) < 1e-12
    print("All checks passed")


if __name__ == "__main__":
    check()
