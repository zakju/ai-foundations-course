"""Unit 10 exercise: solving linear systems.

Fill in every function marked TODO, then run:
    python exercises/10_solving_linear_systems.py
Lesson: lessons/10-solving-linear-systems.md
"""
import numpy as np


def solve(A, b):
    """Solve Ax = b for square, invertible A by Gaussian elimination with partial
    pivoting, then back substitution. Do not call np.linalg.solve or inv."""
    A = np.array(A, float)
    b = np.array(b, float)
    n = len(b)
    raise NotImplementedError("TODO")


def det_2x2(A):
    raise NotImplementedError("TODO")


def inverse_2x2(A):
    """1/det × [[d, -b], [-c, a]]."""
    raise NotImplementedError("TODO")


def check():
    A = [[2, 1, -1], [-3, -1, 2], [-2, 1, 2]]
    b = [8, -11, -3]
    assert np.allclose(solve(A, b), [2, 3, -1])
    rng = np.random.default_rng(0)
    M, y = rng.normal(size=(6, 6)), rng.normal(size=6)
    assert np.allclose(solve(M, y), np.linalg.solve(M, y))
    assert np.allclose(solve([[0, 1], [1, 0]], [2, 3]), [3, 2])   # needs a row swap
    try:
        solve([[1, 2], [2, 4]], [1, 2])
        raise AssertionError("singular matrix not detected")
    except ValueError:
        pass
    assert det_2x2([[3, 8], [4, 6]]) == -14
    assert np.allclose(inverse_2x2([[4, 7], [2, 6]]) @ np.array([[4, 7], [2, 6]]), np.eye(2))
    print("All checks passed")


if __name__ == "__main__":
    check()
