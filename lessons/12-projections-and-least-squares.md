# 12. Projections and least squares

**Part 2, unit 12.** Follows MML ch. 3 (Orthogonal Projections; Orthonormal Basis) and ch. 9 (Linear Regression), plus 18.05 reading 25 (Linear Regression). See [sources](../docs/sources.md).

**After this unit you can:** find the closest point on a line or plane to a given point, derive the normal equations from a picture, and fit a linear regression from scratch. This is **build 1** of the course.

## The question

Daily traffic volume seems to grow with the number of active users. You have 14 days of (users, traffic) pairs, and they **almost** lie on a straight line, but not quite. There's no line through all the points: the system "traffic = $w_0$ + $w_1$ × users" has 14 equations and 2 unknowns, and no exact solution. Yet there's obviously a best line. What makes one line the best, and how do you compute it?

The answer is a beautiful piece of geometry: **the best fit is a projection.**

## 1. Projection onto a line: the closest point

Start small. You have a point $\mathbf{b}$ and a line through the origin in direction $\mathbf{a}$. Which point on the line is **closest** to $\mathbf{b}$?

Drop a perpendicular from $\mathbf{b}$ to the line, like the shadow of a pole when the sun is directly overhead. The foot of that perpendicular is the closest point, called the **projection** $\mathbf{p}$. The leftover $\mathbf{e} = \mathbf{b} - \mathbf{p}$ (the **error**) is perpendicular to the line.

**Why perpendicular means closest:** any other point on the line forms a right triangle with $\mathbf{p}$ and $\mathbf{b}$, and the hypotenuse of a right triangle is always longer than either leg.

![Left: b projected onto the line through a, with error e perpendicular to a. Right: a least-squares line through scattered points, with vertical residuals](images/projection.svg)

**Finding the formula.** $\mathbf{p}$ is on the line, so $\mathbf{p} = c\,\mathbf{a}$ for some number $c$. The error must be perpendicular to $\mathbf{a}$, so their dot product is zero ([unit 9](09-vectors-and-matrices.md)):

$$\mathbf{a} \cdot (\mathbf{b} - c\,\mathbf{a}) = 0 \;\Longrightarrow\; c = \frac{\mathbf{a}\cdot\mathbf{b}}{\mathbf{a}\cdot\mathbf{a}} \;\Longrightarrow\; \mathbf{p} = \frac{\mathbf{a}^\top\mathbf{b}}{\mathbf{a}^\top\mathbf{a}}\,\mathbf{a}$$

**Example:** project $\mathbf{b} = (1, 2)$ onto $\mathbf{a} = (1, 1)$. $c = 3/2$, so $\mathbf{p} = (1.5, 1.5)$. Check: $\mathbf{e} = (-0.5, 0.5)$, and $\mathbf{e}\cdot\mathbf{a} = 0$. ✓

## 2. Projection onto a subspace: the normal equations

Now the real problem. $A\mathbf{x} = \mathbf{b}$ has no solution: $\mathbf{b}$ is outside the column space of $A$ (the set of all reachable $A\mathbf{x}$, from [unit 11](11-vector-spaces-basis-and-rank.md)). So settle for the **closest reachable point**: find $\hat{\mathbf{x}}$ making $A\hat{\mathbf{x}}$ as close as possible to $\mathbf{b}$.

The same geometry applies, one dimension up. The closest point is the projection of $\mathbf{b}$ onto the column space, and the error $\mathbf{b} - A\hat{\mathbf{x}}$ must be perpendicular to the **whole** column space, which means perpendicular to **every column** of $A$. Writing "every column dotted with the error is zero" all at once:

$$A^\top(\mathbf{b} - A\hat{\mathbf{x}}) = \mathbf{0} \quad\Longrightarrow\quad A^\top A\,\hat{\mathbf{x}} = A^\top\mathbf{b}$$

These are the **normal equations** ("normal" is an old word for perpendicular). They turn an unsolvable system into a solvable one with as many equations as unknowns. If the columns of $A$ are independent, $A^\top A$ is invertible and there's exactly one best $\hat{\mathbf{x}}$.

The matrix that does the projecting is

$$P = A(A^\top A)^{-1}A^\top$$

Two telling properties: $P^2 = P$ (projecting twice changes nothing; you're already on the plane) and $P^\top = P$.

**Orthonormal shortcut.** If the columns are perpendicular unit vectors (a matrix $Q$ with $Q^\top Q = I$), then $A^\top A$ is the identity and everything simplifies: $\hat{\mathbf{x}} = Q^\top\mathbf{b}$. Each coordinate is just a dot product. That's why numerical libraries first make the columns orthonormal (a **QR factorization**) instead of forming $A^\top A$, which squares any ill-conditioning.

## 3. Linear regression is a projection

Fit $y \approx w_0 + w_1x$ to points $(x_i, y_i)$. Each point gives one equation $w_0 + w_1x_i = y_i$. Stack them:

$$\underbrace{\begin{bmatrix} 1 & x_1 \\ 1 & x_2 \\ \vdots & \vdots \\ 1 & x_n \end{bmatrix}}_{X}\begin{bmatrix} w_0 \\ w_1 \end{bmatrix} \approx \begin{bmatrix} y_1 \\ y_2 \\ \vdots \\ y_n \end{bmatrix}$$

The column of 1s carries the **intercept** $w_0$. With more features, add more columns. This $X$ is the **design matrix**.

The best weights minimize the total squared vertical error (the orange lines in the right panel above):

$$\hat{\mathbf{w}} = \arg\min_{\mathbf{w}} \|X\mathbf{w} - \mathbf{y}\|^2 = \arg\min_{\mathbf{w}} \sum_i (y_i - \hat{y}_i)^2$$

And minimizing that distance is projecting $\mathbf{y}$ onto the column space of $X$. So the answer is the normal equations: $X^\top X\,\hat{\mathbf{w}} = X^\top\mathbf{y}$.

### Worked example

Fit a line to $(0, 1)$, $(1, 3)$, $(2, 4)$.

1. Design matrix and target: $X = \begin{bmatrix}1 & 0\\1 & 1\\1 & 2\end{bmatrix}$, $\mathbf{y} = (1, 3, 4)$.
2. $X^\top X = \begin{bmatrix}3 & 3\\3 & 5\end{bmatrix}$ (the top-left 3 counts the points; the 3s are $\sum x_i$; the 5 is $\sum x_i^2$).
3. $X^\top\mathbf{y} = (1 + 3 + 4,\ 0 + 3 + 8) = (8, 11)$.
4. Solve $3w_0 + 3w_1 = 8$, $3w_0 + 5w_1 = 11$: subtract to get $2w_1 = 3$, so $w_1 = 1.5$ and $w_0 = 7/6 \approx 1.17$.

Best line: $y \approx 1.17 + 1.5x$.

### Useful facts

- **Why squared error?** Partly geometry (it's a distance), and partly statistics: if the noise is normal, least squares is the **maximum likelihood** estimate ([unit 6](06-maximum-likelihood.md)).
- **One feature:** the slope is $\operatorname{Cov}(x, y)/\operatorname{Var}(x)$, and the line always passes through $(\bar{x}, \bar{y})$.
- **Residuals sum to zero.** The error is perpendicular to every column, including the column of 1s, and "dot product with all 1s is zero" means the residuals add to zero.
- **Goodness of fit:** $R^2 = 1 - \dfrac{\sum (y_i - \hat{y}_i)^2}{\sum (y_i - \bar{y})^2}$ is the share of $y$'s variation the line explains. 1 is a perfect fit; 0 is no better than predicting the average.
- **"Linear" means linear in the weights.** Columns like $x^2$ or $\log x$ are fine, so curves can be fitted the same way.
- **Ridge regression** adds a penalty $\lambda\|\mathbf{w}\|^2$, giving $(X^\top X + \lambda I)\hat{\mathbf{w}} = X^\top\mathbf{y}$. The added $\lambda I$ makes the system solvable even with redundant features ([unit 11](11-vector-spaces-basis-and-rank.md)) and keeps weights from growing huge.

## Try it

```python
import numpy as np
X = np.array([[1, 0], [1, 1], [1, 2]], float)
y = np.array([1, 3, 4], float)
w = np.linalg.solve(X.T @ X, X.T @ y)
print(w)                          # [1.1667, 1.5]
print(X.T @ (y - X @ w))          # [0, 0]: the error is perpendicular to the columns
```

## Back to the question

The best line is the one whose predictions are **closest** to the actual values, measured as total squared error. Geometrically, that's the projection of the traffic vector onto the space of all possible line predictions, and the perpendicular error condition gives the normal equations $X^\top X\mathbf{w} = X^\top\mathbf{y}$: a small, solvable system, however many days of data you have. The exercise builds this from scratch.

## Where it shows up

- **ML:** linear regression is the baseline model and the template for every loss-minimizing model. Gradient descent in [unit 16](16-gradient-descent.md) must reproduce this answer.
- **Security:** baseline forecasting (expected traffic given time of day and users), where a large residual is an anomaly worth a look.

## Must know

> - Projection onto a line: $\mathbf{p} = \frac{\mathbf{a}^\top\mathbf{b}}{\mathbf{a}^\top\mathbf{a}}\mathbf{a}$; the error is perpendicular to $\mathbf{a}$; perpendicular = closest
> - Normal equations: $A^\top A\hat{\mathbf{x}} = A^\top\mathbf{b}$ (the error is perpendicular to every column)
> - $P = A(A^\top A)^{-1}A^\top$; $P^2 = P = P^\top$
> - Regression: add a ones column; $\hat{\mathbf{w}}$ solves $X^\top X\mathbf{w} = X^\top\mathbf{y}$
> - Least squares = MLE under normal noise; residuals sum to zero; ridge adds $\lambda I$

## Common traps

- Forgetting the intercept column.
- Inverting $X^\top X$ when features are redundant ([unit 11](11-vector-spaces-basis-and-rank.md)).
- Reading a high $R^2$ as proof of causation, or of a good model on new data.

## Self-check

1. Project $\mathbf{b} = (3, 1)$ onto $\mathbf{a} = (2, 0)$.
2. Fit $y = w_0 + w_1x$ to $(0, 0)$, $(1, 1)$, $(2, 1)$ with the normal equations.
3. A fitted model's residuals add up to 12. What does that tell you?

<details><summary>Answers</summary>

1. $c = 6/4 = 1.5$, so $\mathbf{p} = (3, 0)$, the shadow on the x-axis.
2. $X^\top X = \begin{bmatrix}3 & 3\\3 & 5\end{bmatrix}$, $X^\top\mathbf{y} = (2, 3)$. Subtracting gives $2w_1 = 1$, so $w_1 = 0.5$, $w_0 = 1/6$: $y \approx 0.17 + 0.5x$.
3. It isn't a least-squares fit with an intercept (or there's a bug), because with an intercept the residuals must sum to zero.

</details>

## Practice

- **Exercise (build 1):** [12_projections_and_least_squares.py](../exercises/12_projections_and_least_squares.py)
- **Problems:** MML ch. 3 exercises on projections, and the 18.05 problems for reading 25 (MML ch. 9 has no exercises)
- **Cards:** [anki/cards/12-projections-and-least-squares.yaml](../anki/cards/12-projections-and-least-squares.yaml)

**Sources:** MML ch. 3 and 9; 18.05 reading 25.
