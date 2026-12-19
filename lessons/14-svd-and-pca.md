# 14. SVD and PCA

**Part 2, unit 14.** Follows MML ch. 4 (Singular Value Decomposition; Matrix Approximation) and ch. 10 (Dimensionality Reduction with Principal Component Analysis). See [sources](../docs/sources.md).

**After this unit you can:** read a singular value decomposition, make the best low-rank approximation of a matrix, and run PCA from scratch: center, decompose, choose $k$, project and reconstruct. This is **build 2** of the course.

## 1. The SVD

**Every** matrix $A$ ($m \times n$), square or not, symmetric or not, factors as

$$A = U\Sigma V^\top$$

- $V$ ($n \times n$, orthogonal): input directions, the **right singular vectors**
- $\Sigma$ ($m \times n$, diagonal): **singular values** $\sigma_1 \ge \sigma_2 \ge \cdots \ge 0$
- $U$ ($m \times m$, orthogonal): output directions, the **left singular vectors**

Geometrically: **rotate, stretch along the axes, rotate.** A circle becomes an ellipse whose semi-axes are the $\sigma_i$.

![The unit circle under V transpose (rotate), Sigma (stretch to an axis-aligned ellipse) and U (rotate): the result is A applied to the circle](images/svd-steps.svg)

**Link to eigenvalues:** the $\mathbf{v}_i$ are eigenvectors of $A^\top A$, the $\mathbf{u}_i$ are eigenvectors of $AA^\top$, and $\sigma_i^2$ are their eigenvalues. The rank equals the number of nonzero $\sigma_i$.

## 2. Low-rank approximation

Write $A$ as a sum of rank-1 pieces, $A = \sum_i \sigma_i\mathbf{u}_i\mathbf{v}_i^\top$, and keep the $k$ largest:

$$A_k = \sum_{i=1}^{k}\sigma_i\mathbf{u}_i\mathbf{v}_i^\top$$

**Eckart–Young:** $A_k$ is the **best** rank-$k$ approximation, and its error is $\|A - A_k\|_F = \sqrt{\sigma_{k+1}^2 + \cdots}$. When the singular values drop fast, a few pieces capture almost everything. That's how compression, denoising and recommender systems work.

## 3. PCA

Given data $X$ ($n$ samples × $d$ features):

1. **Center:** subtract each column's mean. **Standardize** too (divide by each column's standard deviation) if features are in different units.
2. **Decompose:** take the SVD of the centered $X_c = U\Sigma V^\top$. The rows of $V^\top$ are the **principal components**, the orthogonal directions of greatest variance.
3. **Variance:** component $i$ explains variance $\sigma_i^2/(n-1)$. Choose $k$ by the **explained-variance ratio**, often enough to reach 90–99%.
4. **Project:** $Z = X_cV_k$ gives the $k$-dimensional coordinates.
5. **Reconstruct:** $\hat{X} = ZV_k^\top + \text{mean}$ is the best rank-$k$ version of the data.

![A tilted 2-D cloud with PC1 along its long axis and PC2 across it; PC1 explains 92% of the variance](images/pca.svg)

This is the same as the eigendecomposition of the covariance matrix $C = X_c^\top X_c/(n-1)$, whose eigenvectors are the components and eigenvalues the variances ([unit 13](13-eigenvalues-and-eigenvectors.md)). The SVD route is more accurate, because it never forms $X^\top X$.

## Where it shows up

- ML: dimensionality reduction before a model, visualization (2 components), denoising, the pseudo-inverse $A^+ = V\Sigma^+U^\top$ for least squares, and latent semantic analysis.
- Security: **anomaly detection by reconstruction error.** Fit PCA on normal traffic. A new sample that reconstructs badly (a large $\|x - \hat{x}\|$) doesn't follow the normal patterns.

## Must know

> - $A = U\Sigma V^\top$ for every matrix: rotate, stretch, rotate
> - $\sigma_i^2$ = eigenvalues of $A^\top A$; rank = number of nonzero $\sigma_i$
> - Best rank-$k$: keep the $k$ largest; error $= \sqrt{\sum_{i>k}\sigma_i^2}$ (Eckart–Young)
> - PCA: center (and scale), SVD, components = rows of $V^\top$, variance $\sigma_i^2/(n-1)$
> - Choose $k$ by explained-variance ratio; reconstruction error flags anomalies

## Common traps

- Forgetting to center, so the first component points at the mean instead of along the spread.
- Running PCA on unscaled features, where "bytes" dominates "packet count" only because of its units.
- Reading components as causes. They are directions of variance, and the sign is arbitrary.

## Self-check

1. A matrix has singular values 10, 5, 0.1 and 0. What is its rank? What is the error of its best rank-2 approximation?
2. PCA on 50 features gives variances 40, 30, 15, 10, 5 and then near 0. How many components keep 95%?
3. Why does PCA without centering give a misleading first component?

<details><summary>Answers</summary>

1. Rank 3. The error is $\sqrt{0.1^2 + 0^2} = 0.1$.
2. The total is 100. The first four give 95%, so 4.
3. The first direction then mostly points at the data's mean, away from the origin, not along the direction where the data varies.

</details>

## Practice

- **Exercise (build 2):** [14_svd_and_pca.py](../exercises/14_svd_and_pca.py)
- **Problems:** MML ch. 4 exercises on the SVD and matrix approximation (MML ch. 10 has no exercises; the PCA practice is the build)
- **Cards:** [cards/14-svd-and-pca.yaml](../cards/14-svd-and-pca.yaml)

**Sources:** MML ch. 4 and 10. Reconstruction-error anomaly detection is a standard application.
