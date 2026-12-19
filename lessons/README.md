# Lessons

One lesson per unit, written for understanding rather than quick review. Each lesson opens with *The question*, a concrete problem the unit answers; builds the idea from intuition and a picture before the formula; explains why each step works; works examples by hand; gives a short *Try it* snippet in Python; and returns to answer the question. It ends with *Where it shows up*, a *Must know* box, *Common traps*, self-check questions (answers hidden) and links to the unit's exercise and cards. The [methodology](../docs/methodology.md#the-loop-for-each-part) says when to skim a lesson and when to study it in full. (On 2026-12-19 the owner asked for this fuller format; it replaced short refresher lessons.)

| Unit | Lesson | Follows |
|---|---|---|
| | **Part 1: Probability and statistics** | |
| 1 | [Counting and probability](01-counting-and-probability.md) | 18.05 readings 1b, 2 |
| 2 | [Conditional probability and Bayes' rule](02-conditional-probability-and-bayes.md) | 18.05 reading 3 |
| 3 | [Random variables, expected value and variance](03-random-variables.md) | 18.05 readings 4a–6a |
| 4 | [Common distributions, covariance and correlation](04-distributions-and-correlation.md) | 18.05 readings 4a, 4b, 5c, 7a, 7b |
| 5 | [The law of large numbers and the CLT](05-law-of-large-numbers-and-clt.md) | 18.05 reading 6b |
| 6 | [Maximum likelihood estimation](06-maximum-likelihood.md) | 18.05 readings 10a, 10b |
| 7 | [Hypothesis tests and confidence intervals](07-hypothesis-tests-and-confidence-intervals.md) | 18.05 readings 17a–19, 22–24 |
| 8 | [Bayesian inference](08-bayesian-inference.md) | 18.05 readings 11–16, 20 |
| | **Part 2: Linear algebra** | |
| 9 | [Vectors and matrices](09-vectors-and-matrices.md) | MML ch. 2 |
| 10 | [Solving linear systems](10-solving-linear-systems.md) | MML ch. 2 |
| 11 | [Vector spaces, basis and rank](11-vector-spaces-basis-and-rank.md) | MML ch. 2 |
| 12 | [Projections and least squares](12-projections-and-least-squares.md) | MML ch. 3, 9; 18.05 reading 25 |
| 13 | [Eigenvalues and eigenvectors](13-eigenvalues-and-eigenvectors.md) | MML ch. 4 |
| 14 | [SVD and PCA](14-svd-and-pca.md) | MML ch. 4, 10 |
| | **Part 3: Gradients** | |
| 15 | [Derivatives, gradients and the chain rule](15-derivatives-and-gradients.md) | MML ch. 5 |
| 16 | [Gradient descent](16-gradient-descent.md) | MML ch. 7 |

Lesson, card file and exercise share the unit number. The unit list itself lives in [build/units.py](../build/units.py); `build/check.py` checks that this table matches it.

## Conventions

- Every lesson names the source readings it follows ([docs/sources.md](../docs/sources.md)). Anything else is marked as a standard result or an illustration.
- Drafted with AI assistance ([docs/ai-use.md](../docs/ai-use.md)). If a lesson disagrees with its source, the source wins and the lesson gets fixed.
- Diagrams in [images/](images/) are drawn by [build/make_figures.py](../build/make_figures.py), so they can be changed by editing code.
- Math is written in LaTeX between dollar signs, which GitHub renders.
