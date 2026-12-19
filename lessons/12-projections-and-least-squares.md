# 12. Projections and least squares

**Part 2, unit 12.** Follows MML ch. 3 (Orthogonal Projections; Orthonormal Basis) and ch. 9 (Linear Regression), plus 18.05 reading 25 (Linear Regression). See [sources](../docs/sources.md).

**After this unit you can:** project a vector onto a line or subspace, derive and solve the normal equations, and fit a linear regression from scratch. This is **build 1** of the course.

## 1. Projection onto a line

The closest point to $\mathbf{b}$ on the line through $\mathbf{a}$ is the **projection** $\mathbf{p}$. The error $\mathbf{e} = \mathbf{b} - \mathbf{p}$ is perpendicular to $\mathbf{a}$:

$$\mathbf{p} = \frac{\mathbf{a}^\top\mathbf{b}}{\mathbf{a}^\top\mathbf{a}}\,\mathbf{a}$$

![Left: b projected onto the line through a, with error e perpendicular to a. Right: a least-squares line through scattered points, with vertical residuals](images/projection.svg)

## 2. Projection onto a subspace: the normal equations

When $A\mathbf{x} = \mathbf{b}$ has no solution (more equations than unknowns, as with noisy data), find the $\hat{\mathbf{x}}$ whose $A\hat{\mathbf{x}}$ is **closest** to $\mathbf{b}$. That point is the projection of $\mathbf{b}$ onto the column space, so the error must be perpendicular to every column:

$$A^\top(\mathbf{b} - A\hat{\mathbf{x}}) = \mathbf{0} \quad\Longrightarrow\quad A^\top A\,\hat{\mathbf{x}} = A^\top\mathbf{b}$$

These are the **normal equations**. If the columns are independent, $A^\top A$ is invertible, and the **projection matrix** is

$$P = A(A^\top A)^{-1}A^\top, \qquad P^2 = P, \qquad P^\top = P$$

With an **orthonormal** basis $Q$ ($Q^\top Q = I$), all of this simplifies to $\hat{\mathbf{x}} = Q^\top\mathbf{b}$ and $P = QQ^\top$. That's why numerical code first makes the columns orthonormal (a QR factorization) instead of forming $A^\top A$, which squares the condition number.

## 3. Linear regression

Fit $y \approx w_0 + w_1 x_1 + \cdots + w_d x_d$ to $n$ samples. Put a column of ones (for the intercept) next to the features to get the **design matrix** $X$ ($n \times (d+1)$). Then

$$\hat{\mathbf{w}} = \arg\min_{\mathbf{w}} \|X\mathbf{w} - \mathbf{y}\|^2 \quad\text{solves}\quad X^\top X\,\hat{\mathbf{w}} = X^\top\mathbf{y}$$

- **Why squared error?** If $y = X\mathbf{w} + \varepsilon$ with normal noise, least squares is the maximum likelihood estimate ([unit 6](06-maximum-likelihood.md)).
- **Simple regression** ($d = 1$): slope $= \operatorname{Cov}(x, y)/\operatorname{Var}(x)$, and the line passes through $(\bar{x}, \bar{y})$.
- **Goodness of fit:** $R^2 = 1 - \dfrac{\sum (y_i - \hat{y}_i)^2}{\sum (y_i - \bar{y})^2}$, the share of variance explained.
- **"Linear" means linear in $\mathbf{w}$.** Columns like $x^2$ or $\log x$ are fine.
- **Ridge regression** adds $\lambda\|\mathbf{w}\|^2$ to the loss, giving $(X^\top X + \lambda I)\hat{\mathbf{w}} = X^\top\mathbf{y}$. This is always solvable, and it shrinks the weights.

## Where it shows up

- ML: the baseline model, and the template for every loss-minimizing model. Gradient descent in [unit 16](16-gradient-descent.md) must reproduce this answer.
- Security: capacity and baseline forecasting (expected traffic given the time of day), where a large residual is an anomaly.

## Must know

> - Projection onto a line: $\mathbf{p} = \frac{\mathbf{a}^\top\mathbf{b}}{\mathbf{a}^\top\mathbf{a}}\mathbf{a}$; the error is perpendicular to $\mathbf{a}$
> - Normal equations: $A^\top A\hat{\mathbf{x}} = A^\top\mathbf{b}$ (the residual is perpendicular to the column space)
> - $P = A(A^\top A)^{-1}A^\top$; $P^2 = P = P^\top$
> - Regression: add a ones column; $\hat{\mathbf{w}}$ solves $X^\top X\mathbf{w} = X^\top\mathbf{y}$
> - Least squares = MLE under normal noise; ridge adds $\lambda I$

## Common traps

- Forgetting the intercept column.
- Inverting $X^\top X$ when features are collinear ([unit 11](11-vector-spaces-basis-and-rank.md)).
- Reading a high $R^2$ as proof of causation, or of a good model out of sample.

## Self-check

1. Project $\mathbf{b} = (1, 2)$ onto $\mathbf{a} = (1, 1)$.
2. Fit $y = w_0 + w_1 x$ to the points (0, 1), (1, 3) and (2, 4) with the normal equations.
3. Why is the residual vector of a least-squares fit perpendicular to the column of ones? What does that say about the residuals?

<details><summary>Answers</summary>

1. $\frac{3}{2}(1, 1) = (1.5, 1.5)$.
2. $X^\top X = \begin{bmatrix}3 & 3\\3 & 5\end{bmatrix}$ and $X^\top\mathbf{y} = (8, 11)$. So $w_1 = 1.5$ and $w_0 = 7/6$: $y \approx 1.17 + 1.5x$.
3. The normal equations make the residual perpendicular to every column, including the ones column. So the residuals sum to zero.

</details>

## Practice

- **Exercise (build 1):** [12_projections_and_least_squares.py](../exercises/12_projections_and_least_squares.py)
- **Problems:** MML ch. 3 exercises on projections, and the 18.05 problems for reading 25 (MML ch. 9 has no exercises)
- **Cards:** [cards/12-projections-and-least-squares.yaml](../cards/12-projections-and-least-squares.yaml)

**Sources:** MML ch. 3 and 9; 18.05 reading 25.
