# 10. Solving linear systems

**Part 2, unit 10.** Follows MML ch. 2 (Systems of Linear Equations; Solving Systems of Linear Equations; the inverse in Matrices) and ch. 4 (Determinant and Trace). See [sources](../docs/sources.md).

**After this unit you can:** solve $A\mathbf{x} = \mathbf{b}$ by Gaussian elimination, tell from the result whether there are zero, one or infinitely many solutions, and know when an inverse exists and why code avoids computing it.

## 1. Three possible outcomes

Each equation is a line (or plane, or hyperplane). A solution is a point on all of them at once.

![Two lines crossing at one point; two parallel lines with no solution; two equations describing the same line with infinitely many solutions](images/linear-systems.svg)

There is never "exactly two" solutions. If $\mathbf{x}_1$ and $\mathbf{x}_2$ both solve the system, so does every point on the line through them.

## 2. Gaussian elimination

Use the three **row operations**, which don't change the solutions: swap two rows, scale a row by a nonzero number, and add a multiple of one row to another.

1. **Forward elimination:** work column by column. Use the **pivot** (the first nonzero entry) to zero out everything below it. The result is **row echelon form** (upper triangular for a square matrix).
2. **Back substitution:** solve the last equation, then work upward.

**Example.**

$$\begin{aligned} x + y &= 4 \\ x - y &= 0 \end{aligned} \;\Rightarrow\; R_2 \leftarrow R_2 - R_1:\; -2y = -4 \;\Rightarrow\; y = 2,\; x = 2$$

**Reading the echelon form:**
- A row $0 = c$ with $c \ne 0$ means **no solution**.
- A pivot in every column means **exactly one solution**.
- Columns without a pivot give **free variables**, so there are infinitely many solutions.

In code, **partial pivoting** (swapping the row with the largest available pivot to the top) avoids dividing by tiny numbers, which would blow up rounding errors.

## 3. Inverse and determinant

$A^{-1}$ exists (A is **invertible** or **nonsingular**) exactly when any one of these holds, and then all of them do:

- $\det A \ne 0$
- $A\mathbf{x} = \mathbf{b}$ has exactly one solution for every $\mathbf{b}$
- $A\mathbf{x} = \mathbf{0}$ only for $\mathbf{x} = \mathbf{0}$
- the columns are linearly independent (full rank; see [unit 11](11-vector-spaces-basis-and-rank.md))

For a $2 \times 2$ matrix:

$$\begin{bmatrix} a & b \\ c & d \end{bmatrix}^{-1} = \frac{1}{ad - bc}\begin{bmatrix} d & -b \\ -c & a \end{bmatrix}$$

**Determinant facts:** $\det(AB) = \det A \det B$, and $\det(A^\top) = \det A$. Swapping two rows flips the sign. For a triangular matrix it's the product of the diagonal.

**In practice, don't compute $A^{-1}$ to solve a system.** Call a solver (`np.linalg.solve`), which does elimination: it's faster and more accurate. A nearly singular matrix (large **condition number**) makes any answer sensitive to small errors in the data.

## Where it shows up

- ML: the normal equations of least squares ([unit 12](12-projections-and-least-squares.md)) are a linear system. Singular systems show up as perfectly correlated features (multicollinearity).
- Everywhere: circuit analysis, network flows and balancing constraints are linear systems.

## Must know

> - Outcomes: none, one, or infinitely many solutions, never exactly two
> - Elimination: row operations to echelon form, then back substitution
> - $0 = c \ne 0$ means none; a pivot in every column means one; free variables mean infinitely many
> - Invertible ⇔ $\det \ne 0$ ⇔ unique solution ⇔ independent columns
> - $2\times2$ inverse: swap $a, d$, negate $b, c$, divide by $ad - bc$
> - Solve, don't invert

## Common traps

- Doing a row operation on the left side and forgetting the right side.
- Saying "no inverse, so no solution". There may be infinitely many.
- Thinking a tiny determinant means "almost singular". Scaling changes the determinant; the condition number is the right measure.

## Self-check

1. Solve $2x + y = 5$, $x - y = 1$.
2. For which $k$ does $x + 2y = 3$, $2x + ky = 6$ have infinitely many solutions? For which $k$ is there exactly one?
3. Find the inverse of $\begin{bmatrix} 4 & 7 \\ 2 & 6 \end{bmatrix}$.

<details><summary>Answers</summary>

1. Adding the equations gives $3x = 6$, so $x = 2$ and $y = 1$.
2. $k = 4$: the second equation is twice the first, so infinitely many. Any $k \ne 4$ gives exactly one.
3. $\det = 24 - 14 = 10$, so the inverse is $\frac{1}{10}\begin{bmatrix} 6 & -7 \\ -2 & 4 \end{bmatrix}$.

</details>

## Practice

- **Exercise:** [10_solving_linear_systems.py](../exercises/10_solving_linear_systems.py)
- **Problems:** MML ch. 2 end-of-chapter exercises on solving systems and inverses
- **Cards:** [cards/10-solving-linear-systems.yaml](../cards/10-solving-linear-systems.yaml)

**Sources:** MML ch. 2 and ch. 4 (Determinant and Trace). The advice against inverting is standard numerical practice.
