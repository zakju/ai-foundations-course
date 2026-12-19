"""Unit 4 exercise: common distributions, covariance and correlation.

Fill in every function marked TODO, then run:
    python exercises/04_distributions_and_correlation.py
Lesson: lessons/04-distributions-and-correlation.md
"""
import math

import numpy as np


def binomial_pmf(k, n, p):
    # SOLUTION
    return math.comb(n, k) * p ** k * (1 - p) ** (n - k)
    # END SOLUTION


def poisson_pmf(k, lam):
    # SOLUTION
    return math.exp(-lam) * lam ** k / math.factorial(k)
    # END SOLUTION


def normal_cdf(x, mu=0.0, sigma=1.0):
    """P(X <= x) for X ~ N(mu, sigma^2). Hint: Phi(z) = (1 + erf(z / sqrt(2))) / 2."""
    # SOLUTION
    z = (x - mu) / sigma
    return 0.5 * (1 + math.erf(z / math.sqrt(2)))
    # END SOLUTION


def covariance(x, y):
    """Population covariance E[(X - mu_x)(Y - mu_y)] of two arrays, without np.cov."""
    # SOLUTION
    x, y = np.asarray(x, float), np.asarray(y, float)
    return float(np.mean((x - x.mean()) * (y - y.mean())))
    # END SOLUTION


def correlation(x, y):
    """Pearson correlation, without np.corrcoef."""
    # SOLUTION
    return covariance(x, y) / (np.std(x) * np.std(y))
    # END SOLUTION


def check():
    assert abs(sum(binomial_pmf(k, 10, 0.3) for k in range(11)) - 1) < 1e-12
    assert abs(binomial_pmf(3, 10, 0.3) - 0.266827932) < 1e-8
    assert abs(poisson_pmf(0, 4) - math.exp(-4)) < 1e-12
    assert abs(normal_cdf(1.96) - 0.975) < 1e-3
    assert abs(normal_cdf(115, 100, 15) - normal_cdf(1)) < 1e-12
    rng = np.random.default_rng(0)
    x = rng.normal(size=5000)
    y = 0.8 * x + 0.6 * rng.normal(size=5000)
    assert abs(correlation(x, y) - np.corrcoef(x, y)[0, 1]) < 1e-9
    assert abs(correlation(x, x ** 2)) < 0.1  # dependent, yet uncorrelated
    print("All checks passed")


if __name__ == "__main__":
    check()
