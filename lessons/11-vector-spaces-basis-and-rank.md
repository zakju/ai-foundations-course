# 11. Vector spaces, basis and rank

**Part 2, unit 11.** Follows MML ch. 2 (Vector Spaces; Linear Independence; Basis and Rank; Linear Mappings). See [sources](../docs/sources.md).

**After this unit you can:** decide whether vectors are independent, find the dimension of the space they span, compute a matrix's rank, and use the column space and null space to say when $A\mathbf{x} = \mathbf{b}$ can be solved.

## 1. Span and independence

- The **span** of some vectors is everything you can reach with linear combinations $c_1\mathbf{v}_1 + \cdots + c_k\mathbf{v}_k$.
- The vectors are **linearly independent** if no one of them is a combination of the others. Equivalently, $c_1\mathbf{v}_1 + \cdots + c_k\mathbf{v}_k = \mathbf{0}$ only when every $c_i = 0$.

![Two independent vectors span the whole plane (rank 2); two parallel vectors span only a line (rank 1)](images/span-and-rank.svg)

More than $n$ vectors in $\mathbb{R}^n$ are always dependent.

## 2. Subspaces, basis and dimension

A **subspace** is a set closed under addition and scaling: a line or plane **through the origin**, or the whole space. A **basis** is an independent set that spans it. Every basis of a subspace has the same number of vectors, the **dimension**.

Coordinates depend on the basis. Changing basis is multiplying by a matrix, which is what PCA does in [unit 14](14-svd-and-pca.md).

## 3. The subspaces of a matrix

For an $m \times n$ matrix $A$:

| Subspace | What it is | Dimension |
|---|---|---|
| **Column space** $C(A)$ | all $A\mathbf{x}$; the span of the columns | $r$ |
| **Null space** $N(A)$ | all $\mathbf{x}$ with $A\mathbf{x} = \mathbf{0}$ | $n - r$ |
| **Row space** $C(A^\top)$ | the span of the rows | $r$ |

The **rank** $r$ is the number of pivots after elimination. Equivalently, it's the number of independent columns, which always equals the number of independent rows.

**Rank–nullity:** $\operatorname{rank}(A) + \dim N(A) = n$ (the number of columns).

**Solvability:**
- $A\mathbf{x} = \mathbf{b}$ has a solution ⇔ $\mathbf{b} \in C(A)$ ⇔ appending $\mathbf{b}$ as a column doesn't raise the rank.
- If one solution $\mathbf{x}_p$ exists, all solutions are $\mathbf{x}_p + \mathbf{n}$ for $\mathbf{n} \in N(A)$. So the solution is unique ⇔ $N(A) = \{\mathbf{0}\}$ ⇔ $r = n$.

**Full rank:** a square matrix with $r = n$ is invertible ([unit 10](10-solving-linear-systems.md)). A tall data matrix ($n$ samples × $d$ features) with $r < d$ has redundant features.

## Where it shows up

- ML: a feature that is a combination of others (a total next to its parts, a one-hot column next to an intercept) makes $X$ rank-deficient, so least squares has no unique answer. Low-rank structure is the reason PCA and compression work.
- Security: rank deficiency in a set of indicators means some of them add no new information.

## Must know

> - Independent: only the trivial combination gives $\mathbf{0}$
> - Basis = independent + spanning; dimension = size of any basis
> - Rank = number of pivots = independent columns = independent rows
> - Rank–nullity: $r + \dim N(A) = n$
> - Solvable ⇔ $\mathbf{b} \in C(A)$; unique ⇔ $N(A) = \{\mathbf{0}\}$
> - All solutions = one particular solution + the null space

## Common traps

- Calling a line that doesn't pass through the origin a subspace.
- Using the number of rows instead of columns in rank–nullity.
- Expecting $m$ independent columns from an $m \times n$ matrix with $n < m$. The rank is at most $\min(m, n)$.

## Self-check

1. Are $(1, 2, 3)$, $(4, 5, 6)$ and $(7, 8, 9)$ independent?
2. A $4 \times 6$ matrix has rank 3. What is the dimension of its null space? Can $A\mathbf{x} = \mathbf{b}$ be solved for every $\mathbf{b} \in \mathbb{R}^4$?
3. A dataset has columns `bytes_in`, `bytes_out` and `bytes_total = bytes_in + bytes_out`. What is the rank of these three columns, and why does it matter for linear regression?

<details><summary>Answers</summary>

1. No. $(7, 8, 9) = 2(4, 5, 6) - (1, 2, 3)$, so the rank is 2.
2. $6 - 3 = 3$. No: the column space is 3-dimensional inside $\mathbb{R}^4$, so some $\mathbf{b}$ are unreachable.
3. Rank 2. $X^\top X$ is singular, so the weights aren't unique. Drop one column.

</details>

## Practice

- **Exercise:** [11_vector_spaces_basis_and_rank.py](../exercises/11_vector_spaces_basis_and_rank.py)
- **Problems:** MML ch. 2 end-of-chapter exercises on independence, basis and rank
- **Cards:** [cards/11-vector-spaces-basis-and-rank.yaml](../cards/11-vector-spaces-basis-and-rank.yaml)

**Sources:** MML ch. 2. The four-subspaces view is standard (also in 18.06).
