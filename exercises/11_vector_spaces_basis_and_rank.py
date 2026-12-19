"""Unit 11 exercise: vector spaces, basis and rank.

Fill in every function marked TODO, then run:
    python exercises/11_vector_spaces_basis_and_rank.py
Lesson: lessons/11-vector-spaces-basis-and-rank.md
"""
import numpy as np


def rank(A, tol=1e-10):
    """Number of pivots after row reduction (with partial pivoting). Not matrix_rank."""
    A = np.array(A, float)
    m, n = A.shape
    raise NotImplementedError("TODO")


def independent(vectors):
    """True if the vectors are linearly independent."""
    raise NotImplementedError("TODO")


def in_span(v, vectors):
    """True if v is a linear combination of the vectors (adding v doesn't raise the rank)."""
    raise NotImplementedError("TODO")


def nullity(A):
    """Dimension of the null space, by rank–nullity."""
    raise NotImplementedError("TODO")


def check():
    assert rank([[1, 2], [2, 4]]) == 1
    rng = np.random.default_rng(0)
    B = rng.normal(size=(5, 3)) @ rng.normal(size=(3, 6))   # 5×6 of rank 3
    assert rank(B) == np.linalg.matrix_rank(B) == 3
    assert nullity(B) == 3
    assert independent([[1, 0, 0], [0, 1, 0], [1, 1, 1]])
    assert not independent([[1, 2, 3], [2, 4, 6]])
    assert in_span([3, 5, 0], [[1, 0, 0], [0, 1, 0]])
    assert not in_span([0, 0, 1], [[1, 0, 0], [0, 1, 0]])
    print("All checks passed")


if __name__ == "__main__":
    check()
