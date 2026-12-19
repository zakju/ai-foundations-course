# 13. Eigenvalues and eigenvectors

**Part 2, unit 13.** Follows MML ch. 4 (Determinant and Trace; Eigenvalues and Eigenvectors; Eigendecomposition and Diagonalization). See [sources](../docs/sources.md).

**After this unit you can:** find eigenvalues and eigenvectors of small matrices, use trace and determinant as checks, diagonalize a matrix, and use repeated multiplication (power iteration, Markov chains) to find the dominant eigenvector.

## 1. The idea

Most vectors change direction when multiplied by $A$. An **eigenvector** doesn't. It only gets scaled, by its **eigenvalue** $\lambda$:

$$A\mathbf{v} = \lambda\mathbf{v}, \qquad \mathbf{v} \ne \mathbf{0}$$

![Unit vectors before and after A = [[2,1],[1,2]]: grey vectors turn, while the eigenvector along (1,1) is stretched by 3 and the one along (1,-1) is unchanged](images/eigenvectors.svg)

## 2. Finding them

$A\mathbf{v} = \lambda\mathbf{v}$ means $(A - \lambda I)\mathbf{v} = \mathbf{0}$ has a nonzero solution. So $A - \lambda I$ must be singular:

$$\det(A - \lambda I) = 0 \quad\text{(the characteristic equation)}$$

Solve for each $\lambda$, then find $\mathbf{v}$ in the null space of $A - \lambda I$.

**2 × 2 shortcut:** $\lambda^2 - (\operatorname{tr}A)\lambda + \det A = 0$.

**Example.** $A = \begin{bmatrix}2 & 1\\1 & 2\end{bmatrix}$: $\lambda^2 - 4\lambda + 3 = 0$, so $\lambda = 3$ with $\mathbf{v} = (1, 1)$, and $\lambda = 1$ with $\mathbf{v} = (1, -1)$.

**Checks, for any square matrix:** the sum of the eigenvalues is $\operatorname{tr}A$ (the sum of the diagonal), and their product is $\det A$. A zero eigenvalue means singular.

| Matrix | Eigenvalues |
|---|---|
| triangular or diagonal | the diagonal entries |
| $A^k$ | $\lambda^k$ (same eigenvectors) |
| $A^{-1}$ | $1/\lambda$ |
| $A + cI$ | $\lambda + c$ |
| rotation by 90° | complex ($\pm i$): no real direction is kept |

## 3. Diagonalization

If $A$ has $n$ independent eigenvectors, put them in the columns of $V$ and the eigenvalues in the diagonal matrix $\Lambda$:

$$A = V\Lambda V^{-1}, \qquad A^k = V\Lambda^k V^{-1}$$

Powers become easy. Repeated application is dominated by the **largest** $|\lambda|$.

**Symmetric matrices** ($A = A^\top$, such as covariance matrices) are the best case (the **spectral theorem**): the eigenvalues are real, the eigenvectors can be chosen orthonormal, and $A = Q\Lambda Q^\top$. If all $\lambda > 0$, the matrix is **positive definite**: $\mathbf{x}^\top A\mathbf{x} > 0$ for all $\mathbf{x} \ne \mathbf{0}$, which describes a bowl-shaped function ([unit 15](15-derivatives-and-gradients.md)).

## 4. Power iteration and Markov chains

Repeat $\mathbf{x} \leftarrow A\mathbf{x}/\|A\mathbf{x}\|$. The vector lines up with the dominant eigenvector, at a speed set by the ratio $|\lambda_2/\lambda_1|$.

A **Markov chain** with transition matrix $P$ (row $i$ holds the probabilities of moving from state $i$) settles into the **stationary distribution** $\boldsymbol{\pi}$ with $\boldsymbol{\pi}P = \boldsymbol{\pi}$. That's an eigenvector with eigenvalue 1. PageRank is this idea applied to the web's link graph.

## Where it shows up

- ML: PCA ([unit 14](14-svd-and-pca.md)) uses the eigenvectors of the covariance matrix. The Hessian's eigenvalues say whether a point is a minimum and how fast gradient descent converges ([unit 16](16-gradient-descent.md)). Spectral clustering and graph methods use them too.
- Security: Markov models of host or user state; ranking nodes in a network graph by centrality, such as finding the most connected hosts.

## Must know

> - $A\mathbf{v} = \lambda\mathbf{v}$; solve $\det(A - \lambda I) = 0$
> - 2 × 2: $\lambda^2 - (\operatorname{tr}A)\lambda + \det A = 0$
> - Sum of λ = trace; product of λ = det; triangular → the diagonal
> - $A = V\Lambda V^{-1}$, $A^k = V\Lambda^kV^{-1}$
> - Symmetric → real λ, orthonormal eigenvectors, $A = Q\Lambda Q^\top$
> - Power iteration finds the dominant eigenvector; a Markov chain's stationary distribution has λ = 1

## Common traps

- Allowing $\mathbf{v} = \mathbf{0}$. Eigenvectors are nonzero by definition.
- Expecting real eigenvalues from any matrix. That's guaranteed only for symmetric ones.
- Forgetting that any nonzero multiple of an eigenvector is also an eigenvector, which is why software results can differ by sign.

## Self-check

1. Find the eigenvalues of $\begin{bmatrix}4 & 1\\2 & 3\end{bmatrix}$ and an eigenvector for the larger one.
2. A 3 × 3 matrix has eigenvalues 2, 0 and −1. What is its determinant? Is it invertible?
3. A two-state chain moves normal → suspicious with probability 0.1 and suspicious → normal with probability 0.5. What share of the time is spent in "suspicious" in the long run?

<details><summary>Answers</summary>

1. $\lambda^2 - 7\lambda + 10 = 0$, so $\lambda = 5$ and $\lambda = 2$. For 5: $(A - 5I)\mathbf{v} = \mathbf{0}$ gives $-v_1 + v_2 = 0$, so $\mathbf{v} = (1, 1)$.
2. $\det = 0$. It is not invertible.
3. Balance: $0.1\,\pi_N = 0.5\,\pi_S$ with $\pi_N + \pi_S = 1$, so $\pi_S = 1/6 \approx 0.17$.

</details>

## Practice

- **Exercise:** [13_eigenvalues_and_eigenvectors.py](../exercises/13_eigenvalues_and_eigenvectors.py)
- **Problems:** MML ch. 4 end-of-chapter exercises on eigenvalues and diagonalization
- **Cards:** [cards/13-eigenvalues-and-eigenvectors.yaml](../cards/13-eigenvalues-and-eigenvectors.yaml)

**Sources:** MML ch. 4. Power iteration and the Markov-chain link are standard results.
