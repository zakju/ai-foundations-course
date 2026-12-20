# 14. SVD and PCA

**Part 2, unit 14.** Follows MML ch. 4 (Singular Value Decomposition; Matrix Approximation) and ch. 10 (Dimensionality Reduction with Principal Component Analysis). See [sources](../docs/sources.md).

**After this unit you can:** read any matrix as rotate–stretch–rotate, make the best low-rank approximation of a matrix, and run PCA from scratch: center, decompose, choose how many components to keep, project and reconstruct. This is **build 2** of the course.

## The question

Network flows are described by 40 features each. Many of those features move together (bytes and packets, for instance), so the data probably has far fewer than 40 **real** directions of variation. How do you find those few directions? And once you have them, how could they flag a flow that doesn't behave like normal traffic?

The tool is the singular value decomposition (SVD), and its most famous application, principal component analysis (PCA).

## 1. The SVD: every matrix is rotate, stretch, rotate

[Unit 13](13-eigenvalues-and-eigenvectors.md)'s eigendecomposition has two limits: it needs a square matrix, and only symmetric matrices get the nice perpendicular version. The **singular value decomposition** has no such limits. **Every** matrix $A$ ($m \times n$), of any shape, can be written as

$$A = U\Sigma V^\top$$

Read it right to left, as three steps applied to a vector:

1. $V^\top$: **rotate** (an orthogonal matrix: no stretching, no distortion).
2. $\Sigma$ (capital sigma): **stretch** along the coordinate axes, by amounts $\sigma_1 \ge \sigma_2 \ge \cdots \ge 0$, the **singular values**.
3. $U$: **rotate** again (into the output space).

![The unit circle under V transpose (rotate), Sigma (stretch to an axis-aligned ellipse) and U (rotate): the result is A applied to the circle](images/svd-steps.svg)

Follow the circle: the first rotation doesn't change its shape; the stretch turns it into an ellipse along the axes; the last rotation tilts the ellipse into place. So **every linear transformation turns circles into ellipses**, and the singular values are the ellipse's semi-axis lengths. Any matrix, however complicated it looks, is just this.

**Names:** columns of $V$ are the **right singular vectors** (input directions); columns of $U$ are the **left singular vectors** (output directions). The SVD pairs them up: $A\mathbf{v}_i = \sigma_i\mathbf{u}_i$. "Input direction $\mathbf{v}_i$ comes out as output direction $\mathbf{u}_i$, stretched by $\sigma_i$."

**Link to eigenvalues:** the $\mathbf{v}_i$ are eigenvectors of $A^\top A$, the $\mathbf{u}_i$ are eigenvectors of $AA^\top$, and $\sigma_i^2$ are their eigenvalues. The **rank** is the number of nonzero singular values: directions with $\sigma = 0$ are crushed.

## 2. Low-rank approximation: keep the big pieces

Multiply the SVD out, and $A$ becomes a sum of simple pieces, each a single input direction mapped to a single output direction:

$$A = \sigma_1\mathbf{u}_1\mathbf{v}_1^\top + \sigma_2\mathbf{u}_2\mathbf{v}_2^\top + \cdots$$

Each piece is a **rank-1** matrix (every row is a multiple of every other row). The pieces are ordered by importance: $\sigma_1$ is the biggest.

Now drop the small ones and keep only the first $k$:

$$A_k = \sum_{i=1}^{k}\sigma_i\mathbf{u}_i\mathbf{v}_i^\top$$

**Eckart–Young theorem:** $A_k$ is the **best possible** rank-$k$ approximation of $A$. No other rank-$k$ matrix is closer. The error is exactly the size of what was dropped:

$$\|A - A_k\|_F = \sqrt{\sigma_{k+1}^2 + \sigma_{k+2}^2 + \cdots}$$

($\|\cdot\|_F$, the **Frobenius norm**, treats the matrix as one long vector and takes its length.)

**Why this matters:** in real data the singular values often drop fast. Then a handful of pieces capture almost everything, and the rest is mostly noise. Storing $k$ pieces instead of the full matrix is **compression**; dropping the small pieces is **denoising**. A movie-ratings matrix with millions of entries might be well described by 50 pieces, which is the idea behind classic recommender systems.

## 3. PCA: the directions where data varies most

**Principal component analysis** applies the SVD to a data matrix $X$ ($n$ samples as rows, $d$ features as columns) to find the directions in feature space along which the data spreads out most.

![A tilted 2-D cloud with PC1 along its long axis and PC2 across it; PC1 explains 92% of the variance](images/pca.svg)

The cloud above is tilted: neither original feature lines up with its long axis. PCA finds that long axis (PC1) and the perpendicular one (PC2). Measured along PC1, the data varies a lot; along PC2, hardly at all. So one number per point, its PC1 coordinate, captures 92% of the variation.

### The steps

1. **Center:** subtract each column's mean, so the cloud sits at the origin. If features are in different units (bytes versus counts), also **standardize**: divide each column by its standard deviation, so no feature dominates just because of its units.
2. **Decompose:** take the SVD of the preprocessed data, $X_c = U\Sigma V^\top$, where $X_c$ denotes the centered data (or the centered-and-scaled data when standardization is used).
3. **Read the components:** the rows of $V^\top$ are the **principal components**: perpendicular unit directions in feature space, ordered by how much the data spreads along them.
4. **Measure the spread:** the variance along component $i$ is $\sigma_i^2/(n-1)$. Divide by the total to get each component's **explained-variance ratio**.
5. **Choose $k$:** keep enough components to explain most of the variance, often 90–99%.
6. **Project:** $Z = X_cV_k$ gives each sample's $k$ coordinates along the top components: the compressed data.
7. **Reconstruct:** $\hat{X}_c = ZV_k^\top$ reconstructs the preprocessed features. If the data was only centered, recover original units with $\hat{X} = \hat{X}_c + \boldsymbol{\mu}$. If it was standardized using feature standard deviations $\mathbf{s}$, first undo scaling, then centering: $\hat{X} = \hat{X}_c\operatorname{diag}(\mathbf{s}) + \boldsymbol{\mu}$. The mean and scale must be those fitted on the training data. By Eckart–Young, $\hat{X}_c$ is the best rank-$k$ approximation in the preprocessed feature space.

**Same thing, another way:** the principal components are the eigenvectors of the covariance matrix $C = X_c^\top X_c/(n-1)$, and its eigenvalues are the variances. The SVD route gives the same answer more accurately, because it never forms $X^\top X$, which squares rounding errors.

### Worked example (small)

Suppose PCA on 50 features gives component variances 40, 30, 15, 10, 5, and then nearly zero. The total is 100. Cumulative explained variance: 40%, 70%, 85%, 95%, 100%. Four components keep 95%: the data is essentially 4-dimensional, not 50.

## 4. Anomaly detection with PCA

Here's the security payoff. Fit PCA on **normal** traffic and keep the top $k$ components. They describe the patterns normal traffic follows (bytes rise with packets, and so on).

For a new flow, apply the same centering and scaling learned from normal training traffic, project it onto those components and reconstruct it. A normal flow follows the usual patterns, so it reconstructs well. An unusual flow, say bytes without matching packets, breaks the patterns, so part of it lies **outside** the space the components describe, and that part is lost in reconstruction. The **reconstruction error** $\|\mathbf{x} - \hat{\mathbf{x}}\|$ is an anomaly score when the original and reconstructed vectors are expressed in the same coordinate system; an error measured in standardized coordinates is a different score.

## Try it

```python
import numpy as np
rng = np.random.default_rng(0)
t = rng.normal(size=500)
X = np.column_stack([t, 2 * t, -t]) + rng.normal(0, 0.1, (500, 3))   # 3 features, really 1 direction
Xc = X - X.mean(axis=0)
U, S, Vt = np.linalg.svd(Xc, full_matrices=False)
print(S**2 / (S**2).sum())    # about [0.997, 0.002, 0.001]: one direction explains almost everything
print(Vt[0])                  # close to ±(1, 2, -1) / √6
```

## Back to the question

Center and standardize the 40 features, take the SVD, and look at the explained-variance ratios: the few components that cover most of the variance are the real directions of variation. To flag unusual flows, fit those components on normal traffic and score each new flow by how badly it reconstructs, using the same preprocessing for training and new flows. The exercise builds the whole pipeline.

## Where it shows up

- **ML:** dimensionality reduction before modeling, visualization (plot the top 2 components), denoising, compression, the pseudo-inverse $A^+ = V\Sigma^+U^\top$ for least squares, and latent semantic analysis of text.
- **Security:** reconstruction-error anomaly detection, and compact representations of high-dimensional telemetry.

## Must know

> - $A = U\Sigma V^\top$ for every matrix: rotate, stretch, rotate; circles become ellipses
> - $\sigma_i^2$ = eigenvalues of $A^\top A$; rank = number of nonzero $\sigma_i$
> - Best rank-$k$: keep the $k$ largest pieces; error $= \sqrt{\sum_{i>k}\sigma_i^2}$ (Eckart–Young)
> - PCA: center (and scale), SVD, components = rows of $V^\top$, variance $\sigma_i^2/(n-1)$
> - Reconstruct in preprocessed coordinates, then undo scaling (if used) and centering
> - Choose $k$ by explained-variance ratio; reconstruction error flags anomalies

## Common traps

- Forgetting to center, so the first component points at the mean instead of along the spread.
- Running PCA on unscaled features, where the feature with the biggest units wins.
- Comparing standardized inputs to reconstructed values in original units.
- Reading components as causes. They are directions of variance, and their sign is arbitrary.

## Self-check

1. A matrix has singular values 10, 5, 0.1 and 0. What is its rank? What is the error of its best rank-2 approximation?
2. Why does PCA without centering give a misleading first component?
3. A flow has a large PCA reconstruction error but ordinary values in each feature separately. How can that be?

<details><summary>Answers</summary>

1. Rank 3. The error is $\sqrt{0.1^2 + 0^2} = 0.1$.
2. The first direction then mostly points from the origin to the data's mean, not along the direction where the data varies.
3. Each value is normal on its own, but their **combination** breaks the usual relationships between features (say, many bytes with few packets). PCA captures those relationships; single-feature thresholds don't.

</details>

## Practice

- **Exercise (build 2):** [14_svd_and_pca.py](../exercises/14_svd_and_pca.py)
- **Problems:** MML ch. 4 exercises on the SVD and matrix approximation (MML ch. 10 has no exercises; the PCA practice is the build)
- **Cards:** [anki/cards/14-svd-and-pca.yaml](../anki/cards/14-svd-and-pca.yaml)

**Sources:** MML ch. 4 and 10. Reconstruction-error anomaly detection is a standard application.
