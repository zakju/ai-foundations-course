"""Unit 15 exercise: derivatives, gradients and the chain rule.

Fill in every function marked TODO, then run:
    python exercises/15_derivatives_and_gradients.py
Lesson: lessons/15-derivatives-and-gradients.md
"""
import numpy as np


def numerical_gradient(f, x, h=1e-6):
    """Central differences: ∂f/∂x_i ≈ (f(x + h e_i) − f(x − h e_i)) / 2h."""
    x = np.asarray(x, float)
    # SOLUTION
    g = np.zeros_like(x)
    for i in range(x.size):
        e = np.zeros_like(x)
        e[i] = h
        g[i] = (f(x + e) - f(x - e)) / (2 * h)
    return g
    # END SOLUTION


def grad_quadratic(A, x):
    """Gradient of f(x) = xᵀ A x."""
    # SOLUTION
    A = np.asarray(A, float)
    return (A + A.T) @ x
    # END SOLUTION


def grad_squared_error(X, y, w):
    """Gradient of L(w) = ‖Xw − y‖² / n."""
    # SOLUTION
    return 2 * X.T @ (X @ w - y) / len(y)
    # END SOLUTION


def sigmoid(z):
    return 1 / (1 + np.exp(-z))


def grad_log_loss(X, y, w):
    """Gradient of the mean cross-entropy of logistic regression, by the chain rule:
    L = −mean(y log σ(Xw) + (1 − y) log(1 − σ(Xw)))."""
    # SOLUTION
    return X.T @ (sigmoid(X @ w) - y) / len(y)
    # END SOLUTION


def check():
    rng = np.random.default_rng(0)
    A = rng.normal(size=(4, 4))
    x = rng.normal(size=4)
    assert np.allclose(grad_quadratic(A, x), numerical_gradient(lambda v: v @ A @ v, x), atol=1e-5)
    X, y, w = rng.normal(size=(50, 3)), rng.normal(size=50), rng.normal(size=3)
    mse = lambda v: np.mean((X @ v - y) ** 2)
    assert np.allclose(grad_squared_error(X, y, w), numerical_gradient(mse, w), atol=1e-5)
    yb = (rng.random(50) < 0.5).astype(float)
    def log_loss(v):
        p = sigmoid(X @ v)
        return -np.mean(yb * np.log(p) + (1 - yb) * np.log(1 - p))
    assert np.allclose(grad_log_loss(X, yb, w), numerical_gradient(log_loss, w), atol=1e-5)
    s = sigmoid(0.3)
    assert np.isclose(numerical_gradient(lambda z: sigmoid(z[0]), [0.3])[0], s * (1 - s))
    print("All checks passed")


if __name__ == "__main__":
    check()
