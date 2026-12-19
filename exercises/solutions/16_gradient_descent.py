"""Unit 16 exercise: gradient descent. Build: a logistic-regression classifier from scratch.

Fill in every function marked TODO, then run:
    python exercises/16_gradient_descent.py
Lesson: lessons/16-gradient-descent.md
"""
import numpy as np


def gradient_descent(grad, x0, lr, steps):
    """Repeat x ← x − lr · grad(x). Return the final x."""
    x = np.asarray(x0, float)
    # SOLUTION
    for _ in range(steps):
        x = x - lr * grad(x)
    return x
    # END SOLUTION


def sigmoid(z):
    return 1 / (1 + np.exp(-z))


class LogisticRegression:
    """Binary classifier: P(y = 1 | x) = σ(w·x + b), trained by gradient descent on the
    mean cross-entropy. Standardize features first (lesson 16)."""

    def __init__(self, lr=0.5, steps=2000):
        self.lr, self.steps = lr, steps

    def fit(self, X, y):
        X, y = np.asarray(X, float), np.asarray(y, float)
        self.mu, self.sd = X.mean(axis=0), X.std(axis=0)
        Xs = np.column_stack([np.ones(len(X)), (X - self.mu) / self.sd])
        # SOLUTION
        grad = lambda w: Xs.T @ (sigmoid(Xs @ w) - y) / len(y)
        self.w = gradient_descent(grad, np.zeros(Xs.shape[1]), self.lr, self.steps)
        # END SOLUTION
        return self

    def predict_proba(self, X):
        Xs = np.column_stack([np.ones(len(X)), (np.asarray(X, float) - self.mu) / self.sd])
        # SOLUTION
        return sigmoid(Xs @ self.w)
        # END SOLUTION

    def predict(self, X):
        return (self.predict_proba(X) >= 0.5).astype(int)


def check():
    x = gradient_descent(lambda v: 2 * v, [2.8], 0.3, 50)
    assert abs(x[0]) < 1e-6
    # Linear regression by gradient descent agrees with least squares
    rng = np.random.default_rng(0)
    X = np.column_stack([np.ones(100), rng.normal(size=(100, 2))])
    y = X @ np.array([1.0, 2.0, -1.0]) + rng.normal(0, 0.1, 100)
    w = gradient_descent(lambda v: 2 * X.T @ (X @ v - y) / len(y), np.zeros(3), 0.1, 2000)
    assert np.allclose(w, np.linalg.lstsq(X, y, rcond=None)[0], atol=1e-6)
    # Toy "login" data: failed attempts and hour of day; label 1 = malicious session
    n = 600
    fails = np.r_[rng.poisson(1, n // 2), rng.poisson(6, n // 2)]
    hour = np.r_[rng.normal(13, 3, n // 2), rng.normal(3, 3, n // 2)] % 24
    Xc, yc = np.column_stack([fails, hour]), np.r_[np.zeros(n // 2), np.ones(n // 2)]
    idx = rng.permutation(n)
    train, test = idx[:400], idx[400:]
    clf = LogisticRegression().fit(Xc[train], yc[train])
    acc = np.mean(clf.predict(Xc[test]) == yc[test])
    assert acc > 0.9, acc
    print(f"All checks passed (test accuracy {acc:.2f})")


if __name__ == "__main__":
    check()
