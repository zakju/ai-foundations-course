"""Unit 8 exercise: Bayesian inference.

Fill in every function marked TODO, then run:
    python exercises/08_bayesian_inference.py
Lesson: lessons/08-bayesian-inference.md
"""
import numpy as np


def discrete_update(prior, likelihood):
    """Bayes table: prior and likelihood are arrays over the same hypotheses.
    Return the normalized posterior."""
    raise NotImplementedError("TODO")


def beta_binomial_update(a, b, successes, failures):
    """Posterior Beta parameters after the data (conjugate update)."""
    raise NotImplementedError("TODO")


def beta_mean(a, b):
    raise NotImplementedError("TODO")


def grid_posterior(a, b, successes, failures, n=2001):
    """Posterior mean of p computed on a grid (no conjugacy), to check the formula."""
    raise NotImplementedError("TODO")


def predictive_success(a, b):
    """P(next trial is a success) under a Beta(a, b) belief."""
    raise NotImplementedError("TODO")


def check():
    # Three coins: fair, 0.75-heads, 0.25-heads; equal prior; one flip lands heads.
    post = discrete_update([1 / 3] * 3, [0.5, 0.75, 0.25])
    assert np.allclose(post, [1 / 3, 1 / 2, 1 / 6])
    a, b = beta_binomial_update(2, 2, 7, 3)
    assert (a, b) == (9, 5)
    assert abs(beta_mean(a, b) - 9 / 14) < 1e-12
    assert abs(grid_posterior(2, 2, 7, 3) - 9 / 14) < 1e-4
    assert abs(predictive_success(1, 1) - 0.5) < 1e-12
    print("All checks passed")


if __name__ == "__main__":
    check()
