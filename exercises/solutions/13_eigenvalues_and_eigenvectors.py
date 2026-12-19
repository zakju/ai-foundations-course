"""Unit 13 exercise: eigenvalues and eigenvectors.

Fill in every function marked TODO, then run:
    python exercises/13_eigenvalues_and_eigenvectors.py
Lesson: lessons/13-eigenvalues-and-eigenvectors.md
"""
import numpy as np


def eigenvalues_2x2(A):
    """Roots of λ² − (trace)λ + det = 0, largest first (assume they are real)."""
    # SOLUTION
    t = A[0][0] + A[1][1]
    d = A[0][0] * A[1][1] - A[0][1] * A[1][0]
    root = np.sqrt(t * t / 4 - d)
    return t / 2 + root, t / 2 - root
    # END SOLUTION


def power_iteration(A, steps=500, seed=0):
    """Dominant eigenvalue and unit eigenvector: repeat x ← Ax / ‖Ax‖, then λ = xᵀAx."""
    A = np.asarray(A, float)
    x = np.random.default_rng(seed).normal(size=A.shape[0])
    # SOLUTION
    for _ in range(steps):
        x = A @ x
        x /= np.linalg.norm(x)
    return float(x @ A @ x), x
    # END SOLUTION


def stationary_distribution(P, steps=1000):
    """Long-run share of time in each state for a Markov chain with row-stochastic P:
    start uniform and repeat π ← π P (the eigenvector of Pᵀ with eigenvalue 1)."""
    P = np.asarray(P, float)
    # SOLUTION
    pi = np.full(P.shape[0], 1 / P.shape[0])
    for _ in range(steps):
        pi = pi @ P
    return pi
    # END SOLUTION


def check():
    l1, l2 = eigenvalues_2x2([[2, 1], [1, 2]])
    assert np.isclose(l1, 3) and np.isclose(l2, 1)
    rng = np.random.default_rng(1)
    M = rng.normal(size=(5, 5))
    S = M @ M.T                                   # symmetric: real eigenvalues
    lam, v = power_iteration(S)
    assert np.isclose(lam, np.linalg.eigvalsh(S)[-1])
    assert np.allclose(S @ v, lam * v, atol=1e-6)
    vals = np.linalg.eigvals(M)
    assert np.isclose(vals.sum(), np.trace(M)) and np.isclose(np.prod(vals), np.linalg.det(M))
    # Host states: normal, suspicious, compromised
    P = [[0.95, 0.04, 0.01], [0.50, 0.40, 0.10], [0.10, 0.20, 0.70]]
    pi = stationary_distribution(P)
    assert np.allclose(pi @ np.array(P), pi) and np.isclose(pi.sum(), 1)
    print("All checks passed")


if __name__ == "__main__":
    check()
