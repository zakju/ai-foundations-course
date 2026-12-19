# 16. Gradient descent

**Part 3, unit 16.** Follows MML ch. 7 (Optimization Using Gradient Descent; Convex Optimization) and ch. 5 (Backpropagation and Automatic Differentiation). See [sources](../docs/sources.md).

**After this unit you can:** minimize a function by gradient descent, choose and diagnose the learning rate, explain why scaling features matters, use mini-batches, and train a logistic-regression classifier from scratch. This is **build 3** of the course.

## 1. The algorithm

To minimize $f(\mathbf{w})$, step against the gradient ([unit 15](15-derivatives-and-gradients.md)):

$$\mathbf{w} \leftarrow \mathbf{w} - \eta\,\nabla f(\mathbf{w})$$

Here $\eta$ is the **learning rate** (step size). Stop when the gradient is tiny, when $f$ stops improving, or after a fixed number of steps.

## 2. The learning rate

![Gradient descent on x² from x = 2.8: with η = 0.05 the steps crawl; with η = 0.3 they reach the minimum quickly; with η = 1.05 they overshoot further each time and diverge](images/learning-rates.svg)

- Too small: slow. Too large: oscillates or **diverges**, and the loss goes up.
- For a quadratic, the steps converge when $\eta < 2/\lambda_{\max}$, where $\lambda_{\max}$ is the largest eigenvalue of the Hessian ([unit 13](13-eigenvalues-and-eigenvectors.md)).
- **Diagnosis:** plot the loss per step. A loss that rises or jumps around means $\eta$ is too large. A loss that falls in a straight, slow line means it can be raised.

## 3. Conditioning and feature scaling

When one direction is much steeper than another (Hessian eigenvalues far apart), the stable $\eta$ is set by the steep direction. Progress along the flat one crawls, and the path **zig-zags** across a narrow valley.

![Contours of an elongated bowl; gradient-descent steps zig-zag across the narrow axis while creeping along the long one](images/gd-path.svg)

**Standardizing features** (zero mean, unit variance) makes the bowl rounder. It's usually the cheapest speed-up available. **Momentum** and adaptive methods (Adam, RMSProp) are the other fixes: they average gradients or scale each direction separately.

## 4. Convexity

A function is **convex** if every chord lies above the graph. A positive semidefinite Hessian everywhere is the test. For a convex function, every local minimum is global, so gradient descent with a suitable $\eta$ finds the best answer. Least squares and logistic regression are convex. Neural networks are not: there, the start point and the randomness matter.

## 5. Stochastic and mini-batch gradient descent

The loss is an average over $n$ samples, so its gradient is too. Instead of the full average, use a random **mini-batch** of $B$ samples: an unbiased estimate whose noise shrinks like $1/\sqrt{B}$ ([unit 5](05-law-of-large-numbers-and-clt.md)). Steps are much cheaper, which is how all large models are trained. One pass over the data is an **epoch**.

## 6. Build: logistic regression

A binary classifier gives a probability:

$$P(y = 1 \mid \mathbf{x}) = \sigma(\mathbf{w}^\top\mathbf{x} + b), \qquad \sigma(z) = \frac{1}{1 + e^{-z}}$$

![The sigmoid curve maps any score z to a probability between 0 and 1, with 0.5 at z = 0](images/sigmoid.svg)

Train it by minimizing the mean **cross-entropy**, which is the negative log-likelihood of a Bernoulli model ([unit 6](06-maximum-likelihood.md)). Its gradient is $\frac{1}{n}X^\top(\sigma(X\mathbf{w}) - \mathbf{y})$ ([unit 15](15-derivatives-and-gradients.md)). There's no closed form, so gradient descent does the work. The exercise trains one on toy login data (failed attempts and hour of day) and must beat 90% test accuracy.

## Where it shows up

- ML: the engine behind training almost every model, from regression to large neural networks.
- Security: logistic regression is a common, explainable baseline for phishing, malware and fraud scoring. Its weights show which features push the score up.

## Must know

> - $\mathbf{w} \leftarrow \mathbf{w} - \eta\nabla f(\mathbf{w})$
> - η too large → diverges; for a quadratic, need $\eta < 2/\lambda_{\max}$
> - Ill-conditioning → zig-zag; standardize features; momentum and Adam help
> - Convex → every local minimum is global (least squares, logistic regression)
> - Mini-batch gradient is unbiased; noise ∝ $1/\sqrt{B}$
> - Logistic regression: $\sigma(\mathbf{w}^\top\mathbf{x} + b)$, cross-entropy loss, gradient $X^\top(\hat{\mathbf{y}} - \mathbf{y})/n$

## Common traps

- Not standardizing features and then blaming the learning rate.
- Judging training by accuracy alone. Watch the loss, and test on held-out data.
- Standardizing with statistics from the test set. Fit the mean and standard deviation on the training data only, as the exercise does.

## Self-check

1. With $f(x) = 3x^2$, which learning rates make gradient descent converge?
2. Gradient descent on a linear regression shows the loss rising each step. What is the first thing to change?
3. Why can logistic regression use gradient descent from any starting point without worrying about local minima?

<details><summary>Answers</summary>

1. $f'' = 6$, so $0 < \eta < 2/6 = 1/3$.
2. Lower the learning rate. Also check that the features are standardized.
3. Its cross-entropy loss is convex, so any local minimum is the global one.

</details>

## Practice

- **Exercise (build 3):** [16_gradient_descent.py](../exercises/16_gradient_descent.py)
- **Problems:** MML ch. 7 end-of-chapter exercises (gradient descent and convexity)
- **Cards:** [cards/16-gradient-descent.yaml](../cards/16-gradient-descent.yaml)

**Sources:** MML ch. 5 and 7. Logistic regression is not covered in MML; its loss and gradient follow from units 6 and 15.
