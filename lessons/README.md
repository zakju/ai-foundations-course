# AI Foundations Course

**Read these on the website: [zakju.github.io/ai-foundations-course](https://zakju.github.io/ai-foundations-course/)** <!-- repo-only -->

Sixteen lessons on the math behind machine learning: probability and statistics, linear algebra and gradients, each practiced in Python. Every lesson starts from a real question and works up to the formula, so the ideas make sense before they are memorized. Three units end in a from-scratch build in NumPy: linear regression, PCA and a logistic-regression classifier.

> **No longer updated (since December 2026).** Errors may remain. If a lesson disagrees with the source it names, the source is right.
>
> **Superseded by [Meletria](https://www.meletria.com).** Its math course starts with fractions and is planned to reach the topics of this one, most of which are not online there yet (December 2026). Meletria is an invite-only beta for now; this course stays free to read.

> **A free resource for learners.** This course is free to use, made to help people learn the math that machine learning is built on. Created by zakju using AI: Claude (Anthropic) drafted the lessons, exercises, flashcards and diagrams, which follow the topics of MIT OpenCourseWare and *Mathematics for Machine Learning* in their own words, and zakju chose the subject, the goal and the study method. [AI use](../docs/ai-use.md) gives the details and how to report an error.

## How to study

1. **Read a lesson** (30–60 minutes). Go to the named source reading only where the lesson is not enough. Each lesson ends with a *Must know* box, common traps and self-check questions with hidden answers: answer them without looking.
2. **Practice:** fill in the unit's Python [exercise](../docs/exercises.md) until its checks pass, then do the practice problems the lesson lists from the source's problem sets or chapter exercises, and mark them. Solving problems is the skill being trained, so this is the core of each unit.
3. **Remember:** review the unit's cards on the [Flashcards](https://zakju.github.io/ai-foundations-course/flashcards/) page, or unsuspend them in the Anki deck (see [Anki settings](#anki-settings)).

When a part's units are done, take its [final exam](../README.md#final-exams).

**Pace** changes with available time and priority, so the course has no calendar. In active weeks, work through units (roughly 2–4 hours each). In busy weeks, do Anki reviews only (about 5–15 minutes a day), so nothing learned is lost.

### Anki settings

The deck is split into the three parts, and each part into its units. A unit's cards start **suspended** and are unsuspended when the unit is reached, so new cards always follow the lessons. The deck holds only what has to be recalled on demand (formulas, definitions and "when to use what" facts), never worked problems.

- New cards/day: 20 (a unit has 6–10 cards, so they all arrive the day the unit is unsuspended)
- Maximum reviews/day: 9999 (never let reviews pile up)
- FSRS on, desired retention **0.90**. The goal is to keep the material, not to pass one exam.
- To unsuspend a unit: in the browser, search `tag:unit-03` (for unit 3), select all, *Toggle Suspend*.

## Part 1: Probability and statistics

<div class="grid cards" markdown>

-   **[1. Counting and probability](01-counting-and-probability.md)**

    ---

    Counting without listing, the rules of probability, and how soon random values collide.

-   **[2. Conditional probability and Bayes' rule](02-conditional-probability-and-bayes.md)**

    ---

    Updating on new information, and why most alerts from an accurate detector can be false alarms.

-   **[3. Random variables, expected value and variance](03-random-variables.md)**

    ---

    PMFs, PDFs and CDFs, expected value and variance, and the shortcuts for sums and scaling.

-   **[4. Common distributions, covariance and correlation](04-distributions-and-correlation.md)**

    ---

    Which standard distribution fits a situation, and how two quantities move together.

-   **[5. The law of large numbers and the CLT](05-law-of-large-numbers-and-clt.md)**

    ---

    Why averages settle down, standard error, and the central limit theorem.

-   **[6. Maximum likelihood estimation](06-maximum-likelihood.md)**

    ---

    Fitting a parameter to data, and why ML loss functions are negative log-likelihoods.

-   **[7. Hypothesis tests and confidence intervals](07-hypothesis-tests-and-confidence-intervals.md)**

    ---

    Real effect or chance, p-values, the two kinds of error, error bars and the bootstrap.

-   **[8. Bayesian inference](08-bayesian-inference.md)**

    ---

    Beliefs about a parameter, updating them with data, and predictions that carry uncertainty.

</div>

## Part 2: Linear algebra

<div class="grid cards" markdown>

-   **[9. Vectors and matrices](09-vectors-and-matrices.md)**

    ---

    Data as vectors, length, distance and angle, and a matrix as a machine that transforms space.

-   **[10. Solving linear systems](10-solving-linear-systems.md)**

    ---

    Gaussian elimination, when a matrix can be inverted, and why real code avoids inverses.

-   **[11. Vector spaces, basis and rank](11-vector-spaces-basis-and-rank.md)**

    ---

    Redundant information, how many dimensions data really spans, and rank.

-   **[12. Projections and least squares](12-projections-and-least-squares.md)**

    ---

    The closest point on a plane, the normal equations, and **build 1**: linear regression from scratch.

-   **[13. Eigenvalues and eigenvectors](13-eigenvalues-and-eigenvectors.md)**

    ---

    The directions a matrix only stretches, diagonalization, and where a Markov chain settles.

-   **[14. SVD and PCA](14-svd-and-pca.md)**

    ---

    Any matrix as rotate–stretch–rotate, low-rank approximation, and **build 2**: PCA from scratch.

</div>

## Part 3: Gradients

<div class="grid cards" markdown>

-   **[15. Derivatives, gradients and the chain rule](15-derivatives-and-gradients.md)**

    ---

    Slopes, partial derivatives, gradients of ML functions, and backpropagation.

-   **[16. Gradient descent](16-gradient-descent.md)**

    ---

    Learning rates, feature scaling, mini-batches, and **build 3**: a logistic-regression classifier.

</div>

## About these lessons

- Every lesson names the source readings it follows ([sources and credits](../docs/sources.md)). Anything else is marked as a standard result or an illustration. If a lesson disagrees with its source, the source wins and the lesson gets fixed.
- Lesson, card file and exercise share the unit number.
- Each lesson opens with a concrete question, builds the idea from intuition and a picture before the formula, explains why each step works, works examples by hand, and returns to answer the question. On 2026-12-19 the owner asked for this fuller format; it replaced short refresher lessons.
- Math is written in LaTeX between dollar signs. It renders best on the [course website](https://zakju.github.io/ai-foundations-course/). <!-- repo-only -->
- Diagrams in [images/](images/) are drawn by [build/make_figures.py](../build/make_figures.py), so they can be changed by editing code. The unit list lives in [build/units.py](../build/units.py); `build/check.py` checks that this page links every unit. <!-- repo-only -->

License: [CC BY-SA 4.0](../LICENSE-CONTENT) for content, [MIT](../LICENSE) for code.
