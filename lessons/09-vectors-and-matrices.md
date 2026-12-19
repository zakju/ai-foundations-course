# 9. Vectors and matrices

**Part 2, unit 9.** Follows MML ch. 2 (Systems of Linear Equations; Matrices) and ch. 3 (Norms; Inner Products; Lengths and Distances; Angles and Orthogonality). See [sources](../docs/sources.md).

**After this unit you can:** add, scale and dot vectors, measure length and angle, multiply matrices and know when that's allowed, and read a matrix as a transformation.

## 1. Vectors

A vector $\mathbf{x} \in \mathbb{R}^n$ is a list of $n$ numbers. It's a point, an arrow, or (in ML) one sample's features. Vectors add component by component and scale by a number.

![Left: u + v drawn tip to tail. Right: the dot product as the length of a times the projected length of b](images/vectors-and-dot.svg)

**Dot product (inner product):**

$$\mathbf{u} \cdot \mathbf{v} = \mathbf{u}^\top \mathbf{v} = \sum_i u_i v_i = \|\mathbf{u}\|\,\|\mathbf{v}\|\cos\theta$$

- **Length (L2 norm):** $\|\mathbf{u}\| = \sqrt{\mathbf{u}\cdot\mathbf{u}}$. Other norms: L1 $\sum |u_i|$, and L∞ $\max |u_i|$.
- **Orthogonal** (perpendicular) means $\mathbf{u}\cdot\mathbf{v} = 0$.
- **Cosine similarity** $\dfrac{\mathbf{u}\cdot\mathbf{v}}{\|\mathbf{u}\|\|\mathbf{v}\|}$ compares direction and ignores length.
- **Distance** is $\|\mathbf{u} - \mathbf{v}\|$.

## 2. Matrices and their product

An $m \times n$ matrix has $m$ rows and $n$ columns. $AB$ is defined when **$A$'s columns match $B$'s rows**: $(m \times n)(n \times p) = m \times p$. Entry $(i, j)$ is row $i$ of $A$ dotted with column $j$ of $B$.

Two other ways to see $A\mathbf{x}$:

- **Row view:** each entry is a row of $A$ dotted with $\mathbf{x}$.
- **Column view:** $A\mathbf{x} = x_1\mathbf{a}_1 + \cdots + x_n\mathbf{a}_n$, a **linear combination of the columns**. This view drives units 10–12.

Rules:

| Rule | Note |
|---|---|
| $AB \ne BA$ in general | order matters |
| $(AB)C = A(BC)$, $A(B + C) = AB + AC$ | associative, distributive |
| $(AB)^\top = B^\top A^\top$ | the order reverses |
| $(AB)^{-1} = B^{-1}A^{-1}$ | the order reverses |
| $I\mathbf{x} = \mathbf{x}$ | identity matrix |

**Special matrices:** diagonal (scales each axis), symmetric ($A = A^\top$, as with covariance matrices), orthogonal ($Q^\top Q = I$, a rotation or reflection that keeps lengths).

## 3. A matrix is a transformation

$\mathbf{x} \mapsto A\mathbf{x}$ is a **linear map**: it keeps the origin fixed and straight grid lines straight and evenly spaced. **The columns of $A$ are where the basis vectors $\mathbf{e}_1, \mathbf{e}_2, \dots$ land.** The **determinant** is the factor by which areas (or volumes) scale. If it's 0, space is squashed flat and the map can't be undone.

![The unit square and grid before and after A = [[2, 1], [0.5, 1.5]]: the columns of A are the images of e1 and e2, and areas scale by det A = 2.5](images/matrix-transform.svg)

## Where it shows up

- ML: a dataset is an $n \times d$ matrix $X$ (rows are samples), a linear model is $X\mathbf{w}$, and a neural network layer is $\sigma(W\mathbf{x} + \mathbf{b})$. Embeddings are compared by cosine similarity.
- Security: feature vectors for traffic or files, and similarity search over them, such as finding samples close to a known-bad one.

## Must know

> - $\mathbf{u}\cdot\mathbf{v} = \sum u_i v_i = \|\mathbf{u}\|\|\mathbf{v}\|\cos\theta$; 0 means orthogonal
> - $(m \times n)(n \times p) = m \times p$; $AB \ne BA$
> - $A\mathbf{x}$ = combination of the columns of $A$, weighted by $\mathbf{x}$
> - $(AB)^\top = B^\top A^\top$
> - Columns of $A$ = images of the basis vectors; $\det A$ = area scale factor

## Common traps

- Multiplying shapes that don't match. Write the shapes down first.
- Assuming $AB = BA$.
- Treating `*` (elementwise) as `@` (matrix product) in NumPy.

## Self-check

1. $\mathbf{u} = (1, 2, 2)$ and $\mathbf{v} = (2, 0, -1)$. Find $\mathbf{u}\cdot\mathbf{v}$, $\|\mathbf{u}\|$ and the angle between them.
2. $A$ is $3 \times 2$ and $B$ is $2 \times 4$. Which of $AB$, $BA$, $A^\top A$ and $AA^\top$ exist, and what are their shapes?
3. Which matrix rotates the plane 90° counterclockwise?

<details><summary>Answers</summary>

1. $2 + 0 - 2 = 0$ and $\|\mathbf{u}\| = 3$. They are orthogonal (90°).
2. $AB$ is $3 \times 4$. $BA$ is undefined. $A^\top A$ is $2 \times 2$ and $AA^\top$ is $3 \times 3$.
3. $\mathbf{e}_1 \to (0, 1)$ and $\mathbf{e}_2 \to (-1, 0)$, so $\begin{bmatrix}0 & -1\\ 1 & 0\end{bmatrix}$.

</details>

## Practice

- **Exercise:** [09_vectors_and_matrices.py](../exercises/09_vectors_and_matrices.py)
- **Problems:** MML ch. 2 and ch. 3 end-of-chapter exercises on matrices, norms and inner products
- **Cards:** [cards/09-vectors-and-matrices.yaml](../cards/09-vectors-and-matrices.yaml)

**Sources:** MML ch. 2 and 3. The transformation view is standard (also in 18.06).
