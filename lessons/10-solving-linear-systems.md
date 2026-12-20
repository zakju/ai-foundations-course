# 10. Solving linear systems

**Part 2, unit 10.** Follows MML ch. 2 (Systems of Linear Equations; Solving Systems of Linear Equations; the inverse in Matrices) and ch. 4 (Determinant and Trace). See [sources](../docs/sources.md).

**After this unit you can:** solve $A\mathbf{x} = \mathbf{b}$ by Gaussian elimination, tell from the working whether there are zero, one or infinitely many solutions, know when a matrix can be inverted, and explain why real code avoids computing inverses.

## The question

Fitting a model often comes down to solving equations like these, for unknown weights $x$ and $y$:

$$\begin{aligned} 2x + y &= 5 \\ x - y &= 1 \end{aligned}$$

With two unknowns, you can fiddle until it works. With a thousand, you need a method that always works, that tells you when there's no answer or many answers, and that a computer can run without blowing up from rounding errors. What is that method?

## 1. What "solving" means, in pictures

Each equation in two unknowns is a **line**: all the $(x, y)$ pairs that satisfy it. A solution must satisfy every equation at once, so it's a point on **all** the lines. Two lines can relate in only three ways:

![Two lines crossing at one point; two parallel lines with no solution; two equations describing the same line with infinitely many solutions](images/linear-systems.svg)

- **They cross:** exactly one solution.
- **They're parallel:** no solution. The equations contradict each other.
- **They're the same line:** infinitely many solutions. The second equation added no new information.

In three unknowns, equations are planes, and the same three outcomes hold. There's never "exactly two" solutions: if two different points both solve a linear system, every point on the line through them does too.

### The column picture

[Unit 9](09-vectors-and-matrices.md) gave a second way to see $A\mathbf{x} = \mathbf{b}$: find the amounts $x$ and $y$ of each column that mix to make $\mathbf{b}$. For the system above:

$$x\begin{bmatrix} 2 \\ 1 \end{bmatrix} + y\begin{bmatrix} 1 \\ -1 \end{bmatrix} = \begin{bmatrix} 5 \\ 1 \end{bmatrix}$$

"Is there a solution?" becomes "can the columns reach $\mathbf{b}$?". [Unit 11](11-vector-spaces-basis-and-rank.md) develops this view.

## 2. Gaussian elimination: the method that always works

The idea: **simplify the equations, without changing their solutions, until the answer can be read off.**

Three moves never change the solutions:

1. **Swap** two equations.
2. **Multiply** an equation by a nonzero number.
3. **Add a multiple** of one equation to another.

(The third is safe because if both equations are true, any combination of them is also true, and the step can be reversed.)

### Worked example

Solve:

$$\begin{aligned} x + 2y + z &= 4 \\ 2x + 5y + 3z &= 11 \\ x + 3y + 4z &= 11 \end{aligned}$$

**Forward elimination: clear out everything below the diagonal, one column at a time.**

1. Use the first equation's $x$ (the **pivot**) to remove $x$ from the others.
   Row 2 − 2 × Row 1: $y + z = 3$.
   Row 3 − 1 × Row 1: $y + 3z = 7$.
2. Use the new row 2's $y$ to remove $y$ from row 3.
   Row 3 − Row 2: $2z = 4$.

Now the system is a staircase, called **row echelon form**:

$$\begin{aligned} x + 2y + z &= 4 \\ y + z &= 3 \\ 2z &= 4 \end{aligned}$$

**Back substitution: solve from the bottom up.**

- $2z = 4 \Rightarrow z = 2$.
- $y + 2 = 3 \Rightarrow y = 1$.
- $x + 2 + 2 = 4 \Rightarrow x = 0$.

Answer: $(x, y, z) = (0, 1, 2)$. Check in the original third equation: $0 + 3 + 8 = 11$. ✓

### Reading the outcome from the staircase

- A row that says $0 = c$ with $c \ne 0$ (everything cancelled but the right side didn't): **no solution**.
- A pivot in every column: **exactly one solution**.
- A column with no pivot: that variable is **free** (it can be anything, and the others adjust): **infinitely many solutions**.

### Why computers pivot

If a pivot is zero, swap in a row below that has a nonzero entry there. Computers go further and always swap in the row with the **largest** entry in that column (**partial pivoting**). Dividing by a tiny number magnifies rounding errors enormously; choosing large pivots keeps the arithmetic stable.

## 3. The inverse: undoing a transformation

If $A$ transforms space ([unit 9](09-vectors-and-matrices.md)), its **inverse** $A^{-1}$ undoes it: $A^{-1}A = I$. Then $A\mathbf{x} = \mathbf{b}$ has the solution $\mathbf{x} = A^{-1}\mathbf{b}$.

**When does an inverse exist?** When the transformation doesn't flatten space. If $A$ squashes the plane onto a line, many different points land on the same spot, and there's no way to tell which one you started from. All of these say the same thing, and if one holds, they all do:

- $A$ is **invertible**
- $\det A \ne 0$ (areas aren't flattened to zero)
- $A\mathbf{x} = \mathbf{b}$ has exactly one solution for every $\mathbf{b}$
- $A\mathbf{x} = \mathbf{0}$ only for $\mathbf{x} = \mathbf{0}$
- the columns are linearly independent ([unit 11](11-vector-spaces-basis-and-rank.md))

### The 2 × 2 case

$$\begin{bmatrix} a & b \\ c & d \end{bmatrix}^{-1} = \frac{1}{ad - bc}\begin{bmatrix} d & -b \\ -c & a \end{bmatrix}$$

Swap the diagonal, negate the off-diagonal, divide by the determinant $ad - bc$. If the determinant is 0, there's nothing to divide by, which matches the flattening story.

**Example:** $\begin{bmatrix} 4 & 7 \\ 2 & 6 \end{bmatrix}$ has determinant $24 - 14 = 10$, so its inverse is $\frac{1}{10}\begin{bmatrix} 6 & -7 \\ -2 & 4 \end{bmatrix}$.

**Determinant facts:** $\det(AB) = \det A \cdot \det B$ (scale factors multiply); swapping two rows flips the sign; for a triangular matrix, it's the product of the diagonal. That last fact means elimination computes determinants cheaply as a by-product.

### Solve, don't invert

On paper, $\mathbf{x} = A^{-1}\mathbf{b}$ is neat. In code, **don't compute the inverse**: call a solver (`np.linalg.solve`), which runs elimination directly. It's faster and more accurate.

Some systems are **ill-conditioned**: nearly flattened, so tiny changes in $\mathbf{b}$ swing the answer wildly. No method can fully fix that, because the problem itself is sensitive. The **condition number** measures this; it's large for nearly singular matrices. (A small determinant alone isn't a reliable sign, because rescaling a matrix changes its determinant without changing how sensitive it is.)

## Try it

```python
import numpy as np
A = np.array([[1, 2, 1], [2, 5, 3], [1, 3, 4]])
b = np.array([4, 11, 11])
print(np.linalg.solve(A, b))   # [0, 1, 2]
print(np.linalg.cond(A))       # condition number: small means well-behaved
```

## Back to the question

For the system $2x + y = 5$, $x - y = 1$: adding the equations eliminates $y$, giving $3x = 6$, so $x = 2$ and $y = 1$. That's Gaussian elimination in miniature. The same method scales to thousands of unknowns, its staircase reveals whether there are zero, one or infinitely many answers, and with partial pivoting it's numerically stable. That's why it sits inside every linear solver.

## Where it shows up

- **ML:** the normal equations of least squares ([unit 12](12-projections-and-least-squares.md)) are a linear system. A singular or ill-conditioned system shows up as perfectly or nearly perfectly correlated features.
- **Everywhere:** circuit analysis, network flows, balancing constraints and many simulations reduce to linear systems.

## Must know

> - Outcomes: none, one, or infinitely many solutions, never exactly two
> - Elimination: swap, scale, add multiples, to a staircase; then back substitution
> - $0 = c \ne 0$ means none; a pivot in every column means one; a free variable means infinitely many
> - Invertible ⇔ $\det \ne 0$ ⇔ unique solution ⇔ independent columns
> - $2\times2$ inverse: swap $a, d$, negate $b, c$, divide by $ad - bc$
> - Solve, don't invert; pivot on the largest entry

## Common traps

- Doing a row operation on the left side and forgetting the right side.
- Saying "no inverse, so no solution". There may be infinitely many.
- Thinking a tiny determinant means "almost singular". The condition number is the right measure.

## Self-check

1. Solve $x + y = 4$, $x - y = 0$ by elimination.
2. For which $k$ does $x + 2y = 3$, $2x + ky = 6$ have infinitely many solutions? For which $k$ is there exactly one?
3. Find the inverse of $\begin{bmatrix} 3 & 1 \\ 5 & 2 \end{bmatrix}$.

<details><summary>Answers</summary>

1. Row 2 − Row 1: $-2y = -4$, so $y = 2$, then $x = 2$.
2. $k = 4$: the second equation is twice the first, so infinitely many. Any $k \ne 4$ gives exactly one. (No $k$ gives none, because the right sides are also in ratio 2.)
3. $\det = 6 - 5 = 1$, so the inverse is $\begin{bmatrix} 2 & -1 \\ -5 & 3 \end{bmatrix}$.

</details>

## Practice

- **Exercise:** [10_solving_linear_systems.py](../exercises/10_solving_linear_systems.py)
- **Problems:** MML ch. 2 end-of-chapter exercises on solving systems and inverses
- **Cards:** [anki/cards/10-solving-linear-systems.yaml](../anki/cards/10-solving-linear-systems.yaml)

**Sources:** MML ch. 2 and ch. 4 (Determinant and Trace). The advice against inverting is standard numerical practice.
