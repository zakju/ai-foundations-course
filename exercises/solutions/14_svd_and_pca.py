"""Unit 14 exercise: SVD and PCA. Build: PCA from scratch.

Fill in every function marked TODO, then run:
    python exercises/14_svd_and_pca.py
Lesson: lessons/14-svd-and-pca.md
"""
import numpy as np


class PCA:
    """PCA through the SVD of the centered data matrix (rows = samples)."""

    def __init__(self, k):
        self.k = k

    def fit(self, X):
        X = np.asarray(X, float)
        # SOLUTION
        self.mean = X.mean(axis=0)
        _, S, Vt = np.linalg.svd(X - self.mean, full_matrices=False)
        self.components = Vt[: self.k]                     # k × d, rows are unit vectors
        var = S ** 2 / (len(X) - 1)
        self.explained_variance_ratio = var[: self.k] / var.sum()
        # END SOLUTION
        return self

    def transform(self, X):
        """Coordinates of each sample along the k components."""
        # SOLUTION
        return (np.asarray(X, float) - self.mean) @ self.components.T
        # END SOLUTION

    def inverse_transform(self, Z):
        """Back to the original space (the best rank-k reconstruction)."""
        # SOLUTION
        return Z @ self.components + self.mean
        # END SOLUTION


def low_rank(A, k):
    """Best rank-k approximation of A: keep the k largest singular values."""
    # SOLUTION
    U, S, Vt = np.linalg.svd(A, full_matrices=False)
    return U[:, :k] * S[:k] @ Vt[:k]
    # END SOLUTION


def check():
    rng = np.random.default_rng(0)
    # 3-D data that really lives near a 2-D plane
    Z = rng.normal(size=(500, 2)) * [3, 1]
    W = np.linalg.qr(rng.normal(size=(3, 3)))[0][:, :2]
    X = Z @ W.T + 5 + rng.normal(0, 0.05, (500, 3))
    pca = PCA(2).fit(X)
    assert pca.explained_variance_ratio.sum() > 0.99
    cov = np.cov(X, rowvar=False)
    top = np.linalg.eigh(cov)[1][:, ::-1][:, :2]           # eigenvectors of the covariance
    assert np.allclose(np.abs(pca.components @ top), np.eye(2), atol=1e-3)
    back = pca.inverse_transform(pca.transform(X))
    assert np.sqrt(np.mean((X - back) ** 2)) < 0.1
    A = rng.normal(size=(6, 4))
    S = np.linalg.svd(A, compute_uv=False)
    err = np.linalg.norm(A - low_rank(A, 2))               # Frobenius norm
    assert np.isclose(err, np.sqrt(np.sum(S[2:] ** 2)))    # Eckart–Young
    print("All checks passed")


if __name__ == "__main__":
    check()
