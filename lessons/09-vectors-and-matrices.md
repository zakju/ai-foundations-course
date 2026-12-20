# 9. Vectors and matrices

**Part 2, unit 9.** Follows MML ch. 2 (Systems of Linear Equations; Matrices) and ch. 3 (Norms; Inner Products; Lengths and Distances; Angles and Orthogonality). See [sources](../docs/sources.md).

**After this unit you can:** treat data as vectors, measure their length, distance and angle, multiply matrices and know when that's allowed, and read a matrix as a machine that transforms space.

## The question

Two network flows are described by feature vectors: (packets, bytes, duration, distinct ports). One is from a known port scan. How do you measure whether a new flow **looks like** it? And when a model computes $W\mathbf{x}$ for millions of flows, what is that operation actually doing to the data?

Linear algebra is the language for both. This unit covers its basic vocabulary: vectors, the dot product, and matrices.

## 1. Vectors: lists of numbers that are also arrows

A **vector** in $\mathbb{R}^n$ is a list of $n$ numbers, such as $\mathbf{x} = (3, 1)$. Three ways to see it, all useful:

- **A point** in space: the spot at coordinates (3, 1).
- **An arrow** from the origin to that point: it has a length and a direction.
- **A record:** one sample's features, such as (failed logins, hour of day). In ML, every data point is a vector.

Two operations, both done **component by component**:

- **Add:** $(3, 1) + (1, 2) = (4, 3)$. As arrows: put the second arrow's tail at the first arrow's tip ("tip to tail"); the sum goes from the start to the end.
- **Scale:** $2 \cdot (3, 1) = (6, 2)$. Same direction, twice as long. A negative number flips the direction.

![Left: u + v drawn tip to tail. Right: the dot product as the length of a times the projected length of b](images/vectors-and-dot.svg)

## 2. Length, distance and angle

### Length (the norm)

By Pythagoras, the arrow $(3, 4)$ has length $\sqrt{3^2 + 4^2} = 5$. In any number of dimensions:

$$\|\mathbf{u}\| = \sqrt{u_1^2 + u_2^2 + \cdots + u_n^2}$$

This is the **L2 norm**. Other norms measure length differently: the **L1 norm** $\sum |u_i|$ ("city-block" distance, moving only along axes) and the **L∞ norm** $\max |u_i|$ (the biggest single component). ML uses all three, for example in regularization.

**Distance** between two points is the length of the difference: $\|\mathbf{u} - \mathbf{v}\|$.

### The dot product: how much two vectors agree

$$\mathbf{u} \cdot \mathbf{v} = u_1v_1 + u_2v_2 + \cdots + u_nv_n$$

Multiply matching components and add. It's also written $\mathbf{u}^\top\mathbf{v}$. That's the computation; here's the meaning:

$$\mathbf{u} \cdot \mathbf{v} = \|\mathbf{u}\|\,\|\mathbf{v}\|\cos\theta$$

where $\theta$ is the angle between the arrows. So the dot product measures **how much the two point the same way**, scaled by their lengths:

- Same direction ($\theta = 0$, $\cos = 1$): large and positive.
- Perpendicular ($\theta = 90°$, $\cos = 0$): **zero**. Such vectors are called **orthogonal**.
- Opposite ($\theta = 180°$): large and negative.

Geometrically (right panel above), $\mathbf{a} \cdot \mathbf{b}$ is the length of $\mathbf{a}$ times the length of $\mathbf{b}$'s **shadow** on $\mathbf{a}$. That shadow idea becomes projection in [unit 12](12-projections-and-least-squares.md).

### Cosine similarity

Divide out the lengths and you're left with pure direction:

$$\cos\theta = \frac{\mathbf{u}\cdot\mathbf{v}}{\|\mathbf{u}\|\,\|\mathbf{v}\|}$$

This **cosine similarity** is 1 for the same direction, 0 for unrelated, −1 for opposite. It ignores size: a short flow and a long flow with the same **pattern** of features score as similar.

**Worked example.** $\mathbf{u} = (1, 2, 2)$, $\mathbf{v} = (2, 1, 2)$.
- Dot product: $2 + 2 + 4 = 8$.
- Lengths: both $\sqrt{9} = 3$.
- Cosine similarity: $8/9 \approx 0.89$, an angle of about 27°. Quite similar.

## 3. Matrices: grids of numbers that act on vectors

An $m \times n$ **matrix** has $m$ rows and $n$ columns. A dataset is a matrix: $n$ samples as rows, $d$ features as columns. But the deeper view is that a matrix **does something** to vectors.

### Matrix times vector, two ways

$$A\mathbf{x} = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}\begin{bmatrix} 2 \\ 1 \end{bmatrix}$$

**Row view:** each output entry is a row of $A$ dotted with $\mathbf{x}$: $(2\cdot2 + 1\cdot1,\ 1\cdot2 + 2\cdot1) = (5, 4)$.

**Column view:** the output is a **mix of the columns**, with $\mathbf{x}$ giving the amounts:

$$A\mathbf{x} = 2\begin{bmatrix} 2 \\ 1 \end{bmatrix} + 1\begin{bmatrix} 1 \\ 2 \end{bmatrix} = \begin{bmatrix} 5 \\ 4 \end{bmatrix}$$

![Column picture: 2 copies of column a1 = (2,1) plus 1 copy of column a2 = (1,2) lands on b = (5,4)](images/column-picture.svg)

Same answer, different insight. The column view says: **$A\mathbf{x}$ is a recipe, and $\mathbf{x}$ lists how much of each column to use.** Units 10–12 are built on this.

### Matrix times matrix

$AB$ means "apply $B$, then $A$". Entry $(i, j)$ is row $i$ of $A$ dotted with column $j$ of $B$. For that to work, $A$'s rows must be as long as $B$'s columns:

$$(m \times n)(n \times p) = m \times p$$

The inner sizes must match; the outer sizes give the result. **Write the shapes down before multiplying.** It catches most errors.

| Rule | Note |
|---|---|
| $AB \ne BA$ in general | rotating then stretching differs from stretching then rotating |
| $(AB)C = A(BC)$, $A(B + C) = AB + AC$ | grouping and distributing work as usual |
| $(AB)^\top = B^\top A^\top$ | the transpose ($\top$: swap rows and columns) reverses the order |
| $(AB)^{-1} = B^{-1}A^{-1}$ | to undo "B then A", undo A first, like taking off shoes then socks |
| $I\mathbf{x} = \mathbf{x}$ | the identity matrix (1s on the diagonal) does nothing |

**Special matrices:** **diagonal** (scales each axis separately), **symmetric** ($A = A^\top$, as with covariance matrices), **orthogonal** ($Q^\top Q = I$: a rotation or reflection that keeps all lengths and angles).

## 4. A matrix transforms space

Think of $\mathbf{x} \mapsto A\mathbf{x}$ as a machine that moves every point in the plane. For any matrix, this movement is **linear**: the origin stays put, and straight, evenly spaced grid lines stay straight and evenly spaced (though they may tilt, stretch or squash).

![The unit square and grid before and after A = [[2, 1], [0.5, 1.5]]: the columns of A are the images of e1 and e2, and areas scale by det A = 2.5](images/matrix-transform.svg)

**The key fact: the columns of $A$ are where the basis vectors land.** The first column is where $\mathbf{e}_1 = (1, 0)$ goes; the second is where $\mathbf{e}_2 = (0, 1)$ goes. Since every vector is a mix of $\mathbf{e}_1$ and $\mathbf{e}_2$, knowing where those two go tells you where everything goes.

**Example:** which matrix rotates the plane 90° counterclockwise? $\mathbf{e}_1 = (1, 0)$ should go to $(0, 1)$, and $\mathbf{e}_2 = (0, 1)$ to $(-1, 0)$. Those are the columns:

$$R = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$$

The **determinant** $\det A$ is the factor by which the transformation scales areas (volumes in 3D). In the picture, the unit square becomes a parallelogram of area 2.5. A determinant of 0 means space gets **flattened** onto a line or a point, and the transformation can't be undone, which is the subject of [unit 10](10-solving-linear-systems.md).

## Try it

```python
import numpy as np
A = np.array([[2, 1], [0.5, 1.5]])
print(A @ np.array([1, 0]), A @ np.array([0, 1]))   # the columns of A
print(np.linalg.det(A))                              # 2.5
u, v = np.array([1, 2, 2]), np.array([2, 1, 2])
print(u @ v / (np.linalg.norm(u) * np.linalg.norm(v)))   # cosine similarity 0.889
```

In NumPy, `@` is the matrix product; `*` multiplies entry by entry, which is a different operation.

## Back to the question

To ask whether a new flow looks like a port scan, compare their feature vectors by **distance** (how far apart) or **cosine similarity** (same pattern, regardless of scale). In practice features are put on similar scales first, so that bytes don't swamp everything else. And $W\mathbf{x}$, the core of every linear model and neural network layer, is a linear transformation: it builds each output as a weighted mix, stretching and rotating feature space into a new space where the classes become easier to separate.

## Where it shows up

- **ML:** a dataset is an $n \times d$ matrix $X$; a linear model is $X\mathbf{w}$; a neural network layer is $\sigma(W\mathbf{x} + \mathbf{b})$; embeddings are compared by cosine similarity.
- **Security:** feature vectors for traffic, files or users, and similarity search over them, such as finding samples close to a known-bad one.

## Must know

> - $\mathbf{u}\cdot\mathbf{v} = \sum u_i v_i = \|\mathbf{u}\|\|\mathbf{v}\|\cos\theta$; 0 means orthogonal
> - Cosine similarity compares direction, ignoring length
> - $(m \times n)(n \times p) = m \times p$; $AB \ne BA$
> - $A\mathbf{x}$ = combination of the columns of $A$, weighted by $\mathbf{x}$
> - $(AB)^\top = B^\top A^\top$, $(AB)^{-1} = B^{-1}A^{-1}$
> - Columns of $A$ = images of the basis vectors; $\det A$ = area scale factor

## Common traps

- Multiplying shapes that don't match. Write the shapes down first.
- Assuming $AB = BA$.
- Treating `*` (elementwise) as `@` (matrix product) in NumPy.
- Comparing raw feature vectors whose features are on wildly different scales.

## Self-check

1. $\mathbf{u} = (1, 2, 2)$ and $\mathbf{v} = (2, 0, -1)$. Find $\mathbf{u}\cdot\mathbf{v}$, $\|\mathbf{u}\|$ and the angle between them.
2. $A$ is $3 \times 2$ and $B$ is $2 \times 4$. Which of $AB$, $BA$, $A^\top A$ and $AA^\top$ exist, and what are their shapes?
3. Which matrix stretches the x-direction by 3 and leaves the y-direction alone? What is its determinant?

<details><summary>Answers</summary>

1. $2 + 0 - 2 = 0$ and $\|\mathbf{u}\| = 3$. They are orthogonal (90°).
2. $AB$ is $3 \times 4$. $BA$ is undefined. $A^\top A$ is $2 \times 2$ and $AA^\top$ is $3 \times 3$.
3. $\mathbf{e}_1 \to (3, 0)$ and $\mathbf{e}_2 \to (0, 1)$, so $\begin{bmatrix}3 & 0\\ 0 & 1\end{bmatrix}$, with determinant 3 (areas triple).

</details>

## Practice

- **Exercise:** [09_vectors_and_matrices.py](../exercises/09_vectors_and_matrices.py)
- **Problems:** MML ch. 2 and ch. 3 end-of-chapter exercises on matrices, norms and inner products
- **Cards:** [anki/cards/09-vectors-and-matrices.yaml](../anki/cards/09-vectors-and-matrices.yaml)

**Sources:** MML ch. 2 and 3. The transformation view is standard (also in 18.06).
