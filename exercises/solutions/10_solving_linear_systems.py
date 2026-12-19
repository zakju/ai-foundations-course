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
    # SOLUTION
    for col in range(n):
        pivot = col + int(np.argmax(np.abs(A[col:, col])))
        if abs(A[pivot, col]) < 1e-12:
            raise ValueError("matrix is singular")
        A[[col, pivot]], b[[col, pivot]] = A[[pivot, col]], b[[pivot, col]]
        for row in range(col + 1, n):
            m = A[row, col] / A[col, col]
            A[row, col:] -= m * A[col, col:]
            b[row] -= m * b[col]
    x = np.zeros(n)
    for row in range(n - 1, -1, -1):
        x[row] = (b[row] - A[row, row + 1:] @ x[row + 1:]) / A[row, row]
    return x
    # END SOLUTION


def det_2x2(A):
    # SOLUTION
    return A[0][0] * A[1][1] - A[0][1] * A[1][0]
    # END SOLUTION


def inverse_2x2(A):
    """1/det × [[d, -b], [-c, a]]."""
    # SOLUTION
    d = det_2x2(A)
    return np.array([[A[1][1], -A[0][1]], [-A[1][0], A[0][0]]]) / d
    # END SOLUTION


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
