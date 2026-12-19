"""Unit 13 exercise: eigenvalues and eigenvectors.

Fill in every function marked TODO, then run:
    python exercises/13_eigenvalues_and_eigenvectors.py
Lesson: lessons/13-eigenvalues-and-eigenvectors.md
"""
import numpy as np


def eigenvalues_2x2(A):
    """Roots of λ² − (trace)λ + det = 0, largest first (assume they are real)."""
    raise NotImplementedError("TODO")


def power_iteration(A, steps=500, seed=0):
    """Dominant eigenvalue and unit eigenvector: repeat x ← Ax / ‖Ax‖, then λ = xᵀAx."""
    A = np.asarray(A, float)
    x = np.random.default_rng(seed).normal(size=A.shape[0])
    raise NotImplementedError("TODO")


def stationary_distribution(P, steps=1000):
    """Long-run share of time in each state for a Markov chain with row-stochastic P:
    start uniform and repeat π ← π P (the eigenvector of Pᵀ with eigenvalue 1)."""
    P = np.asarray(P, float)
    raise NotImplementedError("TODO")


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
