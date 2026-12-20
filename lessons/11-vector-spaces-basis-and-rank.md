# 11. Vector spaces, basis and rank

**Part 2, unit 11.** Follows MML ch. 2 (Vector Spaces; Linear Independence; Basis and Rank; Linear Mappings). See [sources](../docs/sources.md).

**After this unit you can:** decide whether a set of vectors carries redundant information, find how many dimensions they really span, compute a matrix's rank, and use it to say whether $A\mathbf{x} = \mathbf{b}$ has no solution, one, or many.

## The question

A traffic dataset has three columns: `bytes_in`, `bytes_out` and `bytes_total`. A linear regression on it fails with an error about a "singular matrix". Nothing looks wrong with the data. What happened, and how would you spot the problem in a dataset with 200 columns?

The answer is **rank**: how many genuinely independent directions a set of vectors contains.

## 1. Span: everywhere you can reach

Given some vectors, a **linear combination** is any mix of them: $c_1\mathbf{v}_1 + c_2\mathbf{v}_2 + \cdots$, with any amounts $c_i$ (including negative). The **span** is the set of every point you can reach this way.

Think of each vector as a direction you're allowed to travel, any distance, forwards or backwards:

- One nonzero vector in the plane: you can only travel along one line. The span is a **line**.
- Two vectors pointing in different directions: by mixing them, you can reach **every point in the plane**.
- Two vectors pointing along the same line: mixing them still only reaches that line. The second one added nothing.

![Two independent vectors span the whole plane (rank 2); two parallel vectors span only a line (rank 1)](images/span-and-rank.svg)

## 2. Independence: does each vector add something new?

Vectors are **linearly independent** if none of them can be built from the others. Each one opens up a new direction.

**The precise test:** the only way to mix them into the zero vector is to use zero of each:

$$c_1\mathbf{v}_1 + \cdots + c_k\mathbf{v}_k = \mathbf{0} \quad\text{only when}\quad c_1 = \cdots = c_k = 0$$

**Why this test works:** if some vector were a combination of the others, say $\mathbf{v}_3 = 2\mathbf{v}_1 - \mathbf{v}_2$, then $2\mathbf{v}_1 - \mathbf{v}_2 - \mathbf{v}_3 = \mathbf{0}$, a nonzero mix that gives zero. So "a nonzero mix gives zero" is the same as "one vector is redundant".

**Worked example.** Are $(1, 2, 3)$, $(4, 5, 6)$, $(7, 8, 9)$ independent? Notice $(7, 8, 9) - (4, 5, 6) = (3, 3, 3)$ and $(4, 5, 6) - (1, 2, 3) = (3, 3, 3)$. So $(7, 8, 9) = 2(4, 5, 6) - (1, 2, 3)$. The third adds nothing: **dependent**. All three lie in one plane.

A quick count: in $\mathbb{R}^n$, at most $n$ vectors can be independent. Four vectors in 3D are always dependent; there simply aren't four independent directions.

## 3. Subspaces, basis and dimension

A **subspace** is a flat region through the origin that's closed under mixing: combine any two of its vectors and you stay inside. In 3D: the origin alone, any line through the origin, any plane through the origin, or all of 3D. (A line that misses the origin is not a subspace: scaling by 0 would take you to the origin, outside it.)

A **basis** of a subspace is a set of vectors that:

1. is **independent** (no redundancy), and
2. **spans** the subspace (reaches all of it).

It's a minimal complete set of directions. A subspace has many possible bases, but they always have the **same number** of vectors. That number is the **dimension**: 1 for a line, 2 for a plane.

**Coordinates depend on the basis.** The point (3, 1) in the usual basis has different coordinates in a basis of tilted vectors. Choosing a basis that fits the data well is exactly what PCA does in [unit 14](14-svd-and-pca.md).

## 4. Rank: the true size of a matrix

The **rank** of a matrix is the number of independent columns, which is always the same as the number of independent rows. It's the dimension of everything the matrix can output.

**How to compute it:** run elimination ([unit 10](10-solving-linear-systems.md)) and **count the pivots.** A dependent column does not introduce an additional pivot column. The number of pivot columns equals the matrix's rank.

For an $m \times n$ matrix $A$, three subspaces matter:

| Subspace | What it is | Dimension |
|---|---|---|
| **Column space** $C(A)$ | every possible output $A\mathbf{x}$: the span of the columns | $r$ |
| **Null space** $N(A)$ | every input that $A$ sends to zero: $A\mathbf{x} = \mathbf{0}$ | $n - r$ |
| **Row space** $C(A^\top)$ | the span of the rows | $r$ |

**Rank–nullity:** $\operatorname{rank}(A) + \dim N(A) = n$, the number of columns.

**Intuition:** each of the $n$ input directions either produces a new output direction (counted in the rank) or gets crushed to zero (counted in the null space). Nothing is lost from the count.

## 5. What rank says about solving $A\mathbf{x} = \mathbf{b}$

Combine the column picture with these subspaces:

- **Is there a solution?** Only if $\mathbf{b}$ is reachable, meaning $\mathbf{b}$ is in the column space. Test: add $\mathbf{b}$ as an extra column; if the rank doesn't go up, $\mathbf{b}$ was already reachable.
- **Is it unique?** If $\mathbf{x}_p$ solves it and $\mathbf{n}$ is in the null space, then $A(\mathbf{x}_p + \mathbf{n}) = \mathbf{b} + \mathbf{0} = \mathbf{b}$. So **every solution is one particular solution plus anything from the null space.** The answer is unique only if the null space contains just $\mathbf{0}$, which means rank $= n$.

**Full rank:** a square matrix with rank $n$ is exactly the invertible case from [unit 10](10-solving-linear-systems.md). A data matrix ($n$ samples × $d$ features) with rank less than $d$ has redundant features.

## Try it

```python
import numpy as np
rng = np.random.default_rng(0)
bytes_in, bytes_out = rng.integers(100, 10_000, (2, 50))
X = np.column_stack([bytes_in, bytes_out, bytes_in + bytes_out])
print(np.linalg.matrix_rank(X))           # 2, not 3
print(np.linalg.det(X.T @ X))             # (nearly) 0: singular
```

## Back to the question

`bytes_total` is exactly `bytes_in + bytes_out`, so the three columns are **dependent**: rank 2, not 3. Linear regression needs to solve a system involving $X^\top X$ ([unit 12](12-projections-and-least-squares.md)), and with a redundant column that matrix is singular. In fact infinitely many weight settings fit equally well, because you can shift weight between `bytes_total` and its two parts without changing any prediction (a null-space direction). The fix is to drop one of the three columns. In a 200-column dataset, compare the rank to the number of columns: any gap means redundancy to track down.

## Where it shows up

- **ML:** redundant features (a total next to its parts, a full set of one-hot columns next to an intercept) make $X$ rank-deficient. Low-rank structure is the reason compression and PCA work.
- **Security:** if one indicator is a combination of others, it adds no new information to a detection model.

## Must know

> - Span: everything reachable by mixing; independent: no vector is a mix of the others
> - Independent ⇔ only the all-zero mix gives $\mathbf{0}$
> - Basis = independent + spanning; dimension = size of any basis
> - Rank = number of pivots = independent columns = independent rows
> - Rank–nullity: $r + \dim N(A) = n$ (columns)
> - Solvable ⇔ $\mathbf{b} \in C(A)$; all solutions = one particular solution + the null space; unique ⇔ rank $= n$

## Common traps

- Calling a line that doesn't pass through the origin a subspace.
- Using the number of rows instead of columns in rank–nullity.
- Expecting more independent columns than $\min(m, n)$.

## Self-check

1. Are $(1, 0, 1)$, $(0, 1, 1)$ and $(1, 1, 2)$ independent?
2. A $4 \times 6$ matrix has rank 3. What is the dimension of its null space? Can $A\mathbf{x} = \mathbf{b}$ be solved for every $\mathbf{b} \in \mathbb{R}^4$?
3. A one-hot encoding of 3 protocols (TCP, UDP, other) is added to a model that also has an intercept column of 1s. Why is the design matrix rank-deficient?

<details><summary>Answers</summary>

1. No: $(1, 1, 2) = (1, 0, 1) + (0, 1, 1)$.
2. $6 - 3 = 3$. No: the outputs fill only a 3-dimensional subspace of $\mathbb{R}^4$, so some $\mathbf{b}$ are unreachable.
3. The three one-hot columns always add up to 1 in every row, which equals the intercept column. Drop one protocol column.

</details>

## Practice

- **Exercise:** [11_vector_spaces_basis_and_rank.py](../exercises/11_vector_spaces_basis_and_rank.py)
- **Problems:** MML ch. 2 end-of-chapter exercises on independence, basis and rank
- **Cards:** [anki/cards/11-vector-spaces-basis-and-rank.yaml](../anki/cards/11-vector-spaces-basis-and-rank.yaml)

**Sources:** MML ch. 2. The four-subspaces view is standard (also in 18.06).
