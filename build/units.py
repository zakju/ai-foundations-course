"""The course units: the single list that the build, the checks and the file names follow.

The human-readable unit table is lessons/README.md; check.py verifies the two agree.
"""
from typing import NamedTuple

PARTS = {
    1: "Probability and statistics",
    2: "Linear algebra",
    3: "Gradients",
}


class Unit(NamedTuple):
    part: int
    slug: str   # lesson, card and exercise file stem (exercise uses underscores)
    title: str


UNITS = {
    1: Unit(1, "01-counting-and-probability", "Counting and probability"),
    2: Unit(1, "02-conditional-probability-and-bayes", "Conditional probability and Bayes' rule"),
    3: Unit(1, "03-random-variables", "Random variables, expected value and variance"),
    4: Unit(1, "04-distributions-and-correlation", "Common distributions, covariance and correlation"),
    5: Unit(1, "05-law-of-large-numbers-and-clt", "The law of large numbers and the CLT"),
    6: Unit(1, "06-maximum-likelihood", "Maximum likelihood estimation"),
    7: Unit(1, "07-hypothesis-tests-and-confidence-intervals", "Hypothesis tests and confidence intervals"),
    8: Unit(1, "08-bayesian-inference", "Bayesian inference"),
    9: Unit(2, "09-vectors-and-matrices", "Vectors and matrices"),
    10: Unit(2, "10-solving-linear-systems", "Solving linear systems"),
    11: Unit(2, "11-vector-spaces-basis-and-rank", "Vector spaces, basis and rank"),
    12: Unit(2, "12-projections-and-least-squares", "Projections and least squares"),
    13: Unit(2, "13-eigenvalues-and-eigenvectors", "Eigenvalues and eigenvectors"),
    14: Unit(2, "14-svd-and-pca", "SVD and PCA"),
    15: Unit(3, "15-derivatives-and-gradients", "Derivatives, gradients and the chain rule"),
    16: Unit(3, "16-gradient-descent", "Gradient descent"),
}
