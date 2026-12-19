"""Unit 12 exercise: projections and least squares. Build: linear regression from scratch.

Fill in every function marked TODO, then run:
    python exercises/12_projections_and_least_squares.py
Lesson: lessons/12-projections-and-least-squares.md
"""
import numpy as np


def project_onto_line(b, a):
    """Projection of b onto the line through a."""
    b, a = np.asarray(b, float), np.asarray(a, float)
    # SOLUTION
    return (a @ b) / (a @ a) * a
    # END SOLUTION


def projection_matrix(A):
    """P = A (A^T A)^-1 A^T, projecting onto the column space of A."""
    A = np.asarray(A, float)
    # SOLUTION
    return A @ np.linalg.solve(A.T @ A, A.T)
    # END SOLUTION


def least_squares(A, b):
    """Solve the normal equations A^T A x = A^T b. Not np.linalg.lstsq."""
    A, b = np.asarray(A, float), np.asarray(b, float)
    # SOLUTION
    return np.linalg.solve(A.T @ A, A.T @ b)
    # END SOLUTION


class LinearRegression:
    """Fit y ≈ w0 + w1 x1 + ... + wd xd by least squares."""

    def fit(self, X, y):
        X = np.asarray(X, float)
        # SOLUTION
        design = np.column_stack([np.ones(len(X)), X])
        self.w = least_squares(design, y)
        # END SOLUTION
        return self

    def predict(self, X):
        X = np.asarray(X, float)
        # SOLUTION
        return np.column_stack([np.ones(len(X)), X]) @ self.w
        # END SOLUTION


def r_squared(y, y_hat):
    """1 − SS_residual / SS_total."""
    # SOLUTION
    y = np.asarray(y, float)
    return 1 - np.sum((y - y_hat) ** 2) / np.sum((y - y.mean()) ** 2)
    # END SOLUTION


def check():
    p = project_onto_line([2, 3], [4, 0])
    assert np.allclose(p, [2, 0])
    rng = np.random.default_rng(0)
    A = rng.normal(size=(8, 3))
    P = projection_matrix(A)
    assert np.allclose(P @ P, P) and np.allclose(P, P.T)          # idempotent, symmetric
    b = rng.normal(size=8)
    x = least_squares(A, b)
    assert np.allclose(A.T @ (b - A @ x), 0)                       # residual ⊥ columns
    assert np.allclose(x, np.linalg.lstsq(A, b, rcond=None)[0])
    X = rng.normal(size=(200, 2))
    y = 1.5 + X @ np.array([2.0, -3.0]) + rng.normal(0, 0.1, 200)
    model = LinearRegression().fit(X, y)
    assert np.allclose(model.w, [1.5, 2.0, -3.0], atol=0.05)
    assert r_squared(y, model.predict(X)) > 0.99
    print("All checks passed")


if __name__ == "__main__":
    check()
