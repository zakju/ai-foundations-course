"""Unit 9 exercise: vectors and matrices.

Fill in every function marked TODO (plain Python loops, no NumPy shortcuts), then run:
    python exercises/09_vectors_and_matrices.py
Lesson: lessons/09-vectors-and-matrices.md
"""
import math

import numpy as np


def dot(u, v):
    raise NotImplementedError("TODO")


def norm(u):
    """Euclidean (L2) length."""
    raise NotImplementedError("TODO")


def cosine_similarity(u, v):
    """cos of the angle between u and v: 1 same direction, 0 orthogonal, -1 opposite."""
    raise NotImplementedError("TODO")


def matmul(A, B):
    """Product of an m×n and an n×p matrix given as lists of rows. Entry (i, j) is
    row i of A dotted with column j of B."""
    raise NotImplementedError("TODO")


def check():
    u, v = [3, 4], [4, -3]
    assert dot(u, v) == 0 and norm(u) == 5
    assert abs(cosine_similarity([1, 2, 3], [2, 4, 6]) - 1) < 1e-12
    rng = np.random.default_rng(0)
    A, B = rng.integers(-5, 5, (3, 4)), rng.integers(-5, 5, (4, 2))
    assert np.array_equal(np.array(matmul(A.tolist(), B.tolist())), A @ B)
    S, T = rng.normal(size=(3, 3)), rng.normal(size=(3, 3))
    assert not np.allclose(S @ T, T @ S)          # order matters
    assert np.allclose((S @ T).T, T.T @ S.T)      # (ST)^T = T^T S^T
    print("All checks passed")


if __name__ == "__main__":
    check()
