# 13. Eigenvalues and eigenvectors

**Part 2, unit 13.** Follows MML ch. 4 (Determinant and Trace; Eigenvalues and Eigenvectors; Eigendecomposition and Diagonalization). See [sources](../docs/sources.md).

**After this unit you can:** find the special directions a matrix only stretches, compute them for small matrices, use trace and determinant as checks, diagonalize a matrix to compute its powers, and predict where a repeated process (a Markov chain) settles.

## The question

A simple model tracks each host as **normal** or **suspicious**. Each hour, a normal host turns suspicious with probability 0.1, and a suspicious host returns to normal with probability 0.5. Start anywhere and run this for a long time. What share of the time will a host spend in "suspicious"?

Running the model hour by hour means multiplying by the same matrix again and again. Eigenvectors are the key to what repeated multiplication does, and they answer this directly.

## 1. The idea: directions that don't turn

A matrix transforms space ([unit 9](09-vectors-and-matrices.md)). Feed in a vector, and the output usually points in a **different direction**. But for most matrices there are a few special directions where the output points the **same way** (or exactly opposite) as the input. Along those directions, the matrix acts like simple multiplication by a number.

![Unit vectors before and after A = [[2,1],[1,2]]: grey vectors turn, while the eigenvector along (1,1) is stretched by 3 and the one along (1,-1) is unchanged](images/eigenvectors.svg)

In the picture, the grey arrows all get turned. The blue arrow along (1, 1) stays on its line and is stretched to 3 times its length. The red arrow along (1, −1) stays on its line and isn't stretched at all.

Such a direction is an **eigenvector** ("eigen" is German for "own" or "characteristic"), and the stretch factor is its **eigenvalue** $\lambda$:

$$A\mathbf{v} = \lambda\mathbf{v}, \qquad \mathbf{v} \ne \mathbf{0}$$

- $\lambda > 1$: stretched. $0 < \lambda < 1$: shrunk. $\lambda < 0$: flipped. $\lambda = 0$: crushed to zero.
- Any multiple of an eigenvector is also an eigenvector (same line), which is why software may return $(1, 1)$ or $(-0.707, -0.707)$ for the same answer.

**Check the picture:** $\begin{bmatrix}2 & 1\\1 & 2\end{bmatrix}\begin{bmatrix}1\\1\end{bmatrix} = \begin{bmatrix}3\\3\end{bmatrix} = 3\begin{bmatrix}1\\1\end{bmatrix}$ ✓, and $\begin{bmatrix}2 & 1\\1 & 2\end{bmatrix}\begin{bmatrix}1\\-1\end{bmatrix} = \begin{bmatrix}1\\-1\end{bmatrix}$ ✓ (λ = 1).

## 2. Finding them

Rewrite $A\mathbf{v} = \lambda\mathbf{v}$ as $(A - \lambda I)\mathbf{v} = \mathbf{0}$. A **nonzero** $\mathbf{v}$ satisfies this only if the matrix $A - \lambda I$ crushes some direction to zero, which means it's singular, which means its determinant is zero ([unit 10](10-solving-linear-systems.md)):

$$\det(A - \lambda I) = 0$$

This is the **characteristic equation**. Solve it for $\lambda$; then, for each $\lambda$, find $\mathbf{v}$ by solving $(A - \lambda I)\mathbf{v} = \mathbf{0}$.

**For a 2 × 2 matrix** it's always a quadratic:

$$\lambda^2 - (\operatorname{tr}A)\,\lambda + \det A = 0$$

where the **trace** $\operatorname{tr}A$ is the sum of the diagonal.

### Worked example

$A = \begin{bmatrix}4 & 1\\2 & 3\end{bmatrix}$.

1. $\operatorname{tr}A = 7$, $\det A = 12 - 2 = 10$.
2. $\lambda^2 - 7\lambda + 10 = 0$, which factors as $(\lambda - 5)(\lambda - 2) = 0$. So $\lambda = 5$ and $\lambda = 2$.
3. For $\lambda = 5$: $A - 5I = \begin{bmatrix}-1 & 1\\2 & -2\end{bmatrix}$. The first row says $-v_1 + v_2 = 0$, so $\mathbf{v} = (1, 1)$.
4. For $\lambda = 2$: $A - 2I = \begin{bmatrix}2 & 1\\2 & 1\end{bmatrix}$. So $2v_1 + v_2 = 0$, and $\mathbf{v} = (1, -2)$.

**Built-in checks, for any square matrix:**

- sum of eigenvalues = trace: $5 + 2 = 7$ ✓
- product of eigenvalues = determinant: $5 \times 2 = 10$ ✓

A zero eigenvalue therefore means a zero determinant: the matrix is singular.

| Matrix | Eigenvalues | Why |
|---|---|---|
| triangular or diagonal | the diagonal entries | $\det(A - \lambda I)$ is the product of the diagonal |
| $A^k$ | $\lambda^k$ (same eigenvectors) | stretching by $\lambda$, $k$ times |
| $A^{-1}$ | $1/\lambda$ | undoing a stretch by $\lambda$ |
| $A + cI$ | $\lambda + c$ | adding $c\mathbf{v}$ to $\lambda\mathbf{v}$ |
| rotation by 90° | complex ($\pm i$) | every direction turns, so no real direction is kept |

## 3. Diagonalization: the matrix in its own coordinates

If $A$ has $n$ independent eigenvectors, use them as the coordinate axes. In those coordinates, $A$ just stretches each axis by its eigenvalue: a diagonal matrix. Written out:

$$A = V\Lambda V^{-1}$$

where $V$ has the eigenvectors as columns and $\Lambda$ (capital lambda) has the eigenvalues on the diagonal. Read right to left: convert into eigen-coordinates ($V^{-1}$), stretch each axis ($\Lambda$), convert back ($V$).

**Why bother? Powers become easy.**

$$A^k = V\Lambda^kV^{-1}$$

The inner $V^{-1}V$ pairs cancel, and $\Lambda^k$ just raises each eigenvalue to the $k$th power. So **repeated multiplication is dominated by the eigenvalue of largest magnitude**, provided that direction is present in the starting vector and its magnitude is strictly greater than the others.

### Symmetric matrices: the best case

Symmetric matrices ($A = A^\top$), such as covariance matrices, are especially well-behaved (the **spectral theorem**):

- all eigenvalues are real,
- eigenvectors for different eigenvalues are perpendicular, so they can be chosen orthonormal, and
- $A = Q\Lambda Q^\top$, with $Q$ orthogonal (a pure rotation, no distortion).

If all eigenvalues are positive, the matrix is **positive definite**: $\mathbf{x}^\top A\mathbf{x} > 0$ for every nonzero $\mathbf{x}$. As a function, $\mathbf{x}^\top A\mathbf{x}$ is then a bowl, which matters for minimization ([unit 15](15-derivatives-and-gradients.md), [unit 16](16-gradient-descent.md)).

## 4. Power iteration and Markov chains

**Power iteration** finds a dominant eigenvector by repeatedly multiplying by $A$, rescaling each time so numbers don't explode:

$$\mathbf{x} \leftarrow \frac{A\mathbf{x}}{\|A\mathbf{x}\|}$$

**When it converges:** the usual guarantee requires one eigenvalue whose magnitude is strictly larger than all others, and a starting vector with a nonzero component along its eigenvector. For a positive dominant eigenvalue, the normalized vector approaches that direction; for a negative one, its sign may alternate. Without these conditions, the iteration can fail to select a unique direction. The rate depends on the magnitude ratio of the two largest eigenvalues: if they're close, it takes many steps.

A **Markov chain** is a system that hops between states with fixed probabilities. Put them in a **transition matrix** $P$, where row $i$ lists the chances of moving from state $i$ to each state. If $\boldsymbol{\pi}$ is today's probability of being in each state (a row vector), tomorrow's is $\boldsymbol{\pi}P$. Repeating this multiplication resembles power iteration, but probability vectors are already normalized.

Where it settles is the **stationary distribution**: a $\boldsymbol{\pi}$ that doesn't change, $\boldsymbol{\pi}P = \boldsymbol{\pi}$. So $\boldsymbol{\pi}$ is a **left** eigenvector of $P$ with eigenvalue 1 (equivalently, an eigenvector of $P^\top$). The ordinary eigenvector of $P$ for eigenvalue 1 is just $(1, 1, \dots, 1)$, because every row adds to 1. A stationary distribution need not be the limit from every starting state; convergence requires further conditions on the chain. Google's original PageRank is this idea: a random surfer clicking links settles into visiting each page at a steady rate, and that rate is the page's rank.

## Try it

```python
import numpy as np
P = np.array([[0.9, 0.1],     # from normal: stay 0.9, turn suspicious 0.1
              [0.5, 0.5]])    # from suspicious: return 0.5, stay 0.5
pi = np.array([1.0, 0.0])     # start normal
for hour in range(50):
    pi = pi @ P
print(pi)                     # about [0.833, 0.167]
```

## Back to the question

Stationary means the flow out of "normal" equals the flow back in: $0.1\,\pi_N = 0.5\,\pi_S$, so $\pi_N = 5\pi_S$. With $\pi_N + \pi_S = 1$, that gives $\pi_S = 1/6 \approx 17\%$. In the long run a host spends about one hour in six flagged as suspicious, wherever it started. That vector is the left eigenvector of $P$ for eigenvalue 1, and repeated multiplication finds it.

## Where it shows up

- **ML:** PCA ([unit 14](14-svd-and-pca.md)) uses the eigenvectors of the covariance matrix. The eigenvalues of the loss function's curvature (the Hessian) decide whether a point is a minimum and how fast gradient descent converges ([unit 16](16-gradient-descent.md)). Spectral clustering and graph methods use them too.
- **Security:** Markov models of host or user states; ranking nodes in a network graph by centrality, such as finding the most connected hosts.

## Must know

> - $A\mathbf{v} = \lambda\mathbf{v}$: directions that are only stretched; solve $\det(A - \lambda I) = 0$
> - 2 × 2: $\lambda^2 - (\operatorname{tr}A)\lambda + \det A = 0$
> - Sum of λ = trace; product of λ = det; triangular → the diagonal
> - $A = V\Lambda V^{-1}$, $A^k = V\Lambda^kV^{-1}$: a unique largest $|\lambda|$ dominates if the start contains its direction
> - Symmetric → real λ, orthonormal eigenvectors, $A = Q\Lambda Q^\top$
> - Power iteration needs a unique dominant magnitude and a suitable start; a Markov chain's stationary distribution has λ = 1

## Common traps

- Allowing $\mathbf{v} = \mathbf{0}$. Eigenvectors are nonzero by definition.
- Expecting real eigenvalues from any matrix. That's guaranteed for symmetric ones.
- Assuming power iteration converges from every starting vector.
- Being thrown by sign or scale differences between software and hand answers.

## Self-check

1. Find the eigenvalues of $\begin{bmatrix}5 & 2\\2 & 2\end{bmatrix}$ and an eigenvector for the larger one.
2. A 3 × 3 matrix has eigenvalues 2, 0 and −1. What is its determinant? Is it invertible?
3. If $A$ has eigenvalues 0.9 and 0.5, what happens to $A^k\mathbf{x}$ as $k$ grows?

<details><summary>Answers</summary>

1. Trace 7, determinant 6: $\lambda^2 - 7\lambda + 6 = 0$, so $\lambda = 6$ and $1$. For 6: $A - 6I = \begin{bmatrix}-1 & 2\\2 & -4\end{bmatrix}$, so $\mathbf{v} = (2, 1)$.
2. $\det = 0$. It is not invertible.
3. It shrinks to zero. If the starting vector has a component along the 0.9 eigenvector, that component decays more slowly than the one along the 0.5 eigenvector, so the direction approaches the 0.9 eigenvector.

</details>

## Practice

- **Exercise:** [13_eigenvalues_and_eigenvectors.py](../exercises/13_eigenvalues_and_eigenvectors.py)
- **Problems:** MML ch. 4 end-of-chapter exercises on eigenvalues and diagonalization
- **Cards:** [anki/cards/13-eigenvalues-and-eigenvectors.yaml](../anki/cards/13-eigenvalues-and-eigenvectors.yaml)

**Sources:** MML ch. 4. Power iteration, Markov chains and PageRank are standard results.
