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
    # SOLUTION
    r = 0
    for col in range(n):
        if r == m:
            break
        pivot = r + int(np.argmax(np.abs(A[r:, col])))
        if abs(A[pivot, col]) < tol:
            continue
        A[[r, pivot]] = A[[pivot, r]]
        A[r + 1:] -= np.outer(A[r + 1:, col] / A[r, col], A[r])
        r += 1
    return r
    # END SOLUTION


def independent(vectors):
    """True if the vectors are linearly independent."""
    # SOLUTION
    return rank(np.column_stack(vectors)) == len(vectors)
    # END SOLUTION


def in_span(v, vectors):
    """True if v is a linear combination of the vectors (adding v doesn't raise the rank)."""
    # SOLUTION
    M = np.column_stack(vectors)
    return rank(np.column_stack([M, v])) == rank(M)
    # END SOLUTION


def nullity(A):
    """Dimension of the null space, by rank–nullity."""
    # SOLUTION
    return np.array(A).shape[1] - rank(A)
    # END SOLUTION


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
