# 16. Gradient descent

**Part 3, unit 16.** Follows MML ch. 7 (Optimization Using Gradient Descent; Convex Optimization) and ch. 5 (Backpropagation and Automatic Differentiation). See [sources](../docs/sources.md).

**After this unit you can:** minimize a function by gradient descent, explain why a sufficiently small step lowers a smooth loss, choose and diagnose the learning rate, explain why scaling features matters, use mini-batches, and train a logistic-regression classifier from scratch. This is **build 3** of the course.

## The question

A login-risk classifier has to learn two weights from 400 labeled sessions (failed attempts and hour of day; label 1 = malicious). Unlike least squares ([unit 12](12-projections-and-least-squares.md)), there is no formula that hands over the best weights. All that can be computed at any point is the gradient: which way is uphill, and how steeply ([unit 15](15-derivatives-and-gradients.md)).

Is that enough to find the best weights? And how big should each step be: why does one step size reach the answer in a few steps, another crawl, and a third blow up?

## 1. The idea: walk downhill in the fog

A hiker on a foggy hillside can't see the valley, only the slope underfoot. A sensible rule: feel which way is steepest downhill, take a step that way, repeat. That is **gradient descent**. To minimize $f(\mathbf{w})$:

$$\mathbf{w} \leftarrow \mathbf{w} - \eta\,\nabla f(\mathbf{w})$$

Here $\eta$ (eta) is the **learning rate**, the step size. Stop when the gradient is tiny, when $f$ stops improving, or after a fixed number of steps.

**Why each small step goes down.** Zoomed in, a differentiable $f$ is nearly flat-tilted (a plane), so a small move $\Delta\mathbf{w}$ changes $f$ by about $\nabla f\cdot\Delta\mathbf{w}$ ([unit 15](15-derivatives-and-gradients.md)). With $\Delta\mathbf{w} = -\eta\nabla f$:

$$f(\mathbf{w} - \eta\nabla f) \approx f(\mathbf{w}) - \eta\,\|\nabla f\|^2$$

The subtracted term is nonnegative, so for a sufficiently small positive $\eta$ the loss falls at a point with a nonzero gradient, provided the function is differentiable there. The catch is "small enough": the plane approximation only holds nearby.

**Worked example.** $f(w) = (w - 3)^2$, so $f'(w) = 2(w - 3)$. Start at $w = 0$ with $\eta = 0.25$:

| Step | $w$ | $f'(w)$ | new $w = w - 0.25 f'(w)$ |
|---|---|---|---|
| 1 | 0 | −6 | 1.5 |
| 2 | 1.5 | −3 | 2.25 |
| 3 | 2.25 | −1.5 | 2.625 |
| 4 | 2.625 | −0.75 | 2.8125 |

Each step halves the distance to the minimum at 3. The steps shrink on their own, because the slope flattens near the bottom.

## 2. The learning rate

That halving is no accident. For $f(w) = \tfrac{\lambda}{2}w^2$ with **positive curvature $\lambda > 0$** (a quadratic bowl with minimum at 0), one step gives

$$w \leftarrow w - \eta\lambda w = (1 - \eta\lambda)\,w$$

Every step multiplies the distance to the minimum by the same factor $1 - \eta\lambda$. (Above, $\lambda = 2$ and $\eta = 0.25$, so the factor is 0.5.) Everything about the step size follows from that factor:

- $0 < 1 - \eta\lambda < 1$: shrinks steadily from one side. Small $\eta$ means a factor near 1: **slow**.
- $-1 < 1 - \eta\lambda < 0$: overshoots and bounces from side to side, but still shrinks.
- $|1 - \eta\lambda| > 1$: each step lands **farther** away. The loss goes up: **divergence**.

For this positive-curvature quadratic, the iterates converge exactly when $0 < \eta < 2/\lambda$. For a **positive-definite quadratic objective** with a symmetric positive-definite Hessian $H$, the corresponding fixed-step condition is $0 < \eta < 2/\lambda_{\max}(H)$, where $\lambda_{\max}$ is the largest eigenvalue ([unit 13](13-eigenvalues-and-eigenvectors.md)). This is not a universal convergence guarantee for arbitrary functions; general smooth convex and nonconvex objectives require additional assumptions.

![Gradient descent on x² from x = 2.8: with η = 0.05 the steps crawl; with η = 0.3 they reach the minimum quickly; with η = 1.05 they overshoot further each time and diverge](images/learning-rates.svg)

In the picture, $f = x^2$ has $\lambda = 2$, so the limit is $\eta < 1$:

| η | factor $1 - 2\eta$ | distance after 5 steps (start 2.8) |
|---|---|---|
| 0.05 | 0.9 | 1.65 (crawling) |
| 0.3 | 0.4 | 0.029 (nearly there) |
| 1.05 | −1.1 | 4.5, on the other side (diverging) |

**Diagnosis in practice:** plot the loss at every step. A loss that rises or jumps around may mean $\eta$ is too large. A loss that falls very slowly may permit a larger $\eta$.

## 3. Conditioning and feature scaling

Now two weights, with different curvature in each direction: $f(x, y) = x^2 + 10y^2$. The Hessian is $\begin{bmatrix}2 & 0\\0 & 20\end{bmatrix}$, and each direction shrinks by its own factor, $1 - 2\eta$ for $x$ and $1 - 20\eta$ for $y$.

The steep direction ($\lambda = 20$) caps the learning rate at $\eta < 0.1$. At $\eta = 0.09$, the $y$ factor is $-0.8$ (bouncing across the valley) and the $x$ factor is $0.82$ (creeping along it). Shrinking the $x$ error to 1% takes about 24 steps, and the path **zig-zags** down a narrow valley:

![Contours of an elongated bowl; gradient-descent steps zig-zag across the narrow axis while creeping along the long one](images/gd-path.svg)

The ratio $\lambda_{\max}/\lambda_{\min}$ is the **condition number** for this positive-definite quadratic. The larger it is, the slower fixed-step gradient descent can go. For $f = x^2 + y^2$ (ratio 1, a round bowl), $\eta = 0.5$ makes both factors zero and reaches the minimum in **one** step.

**Why features cause this.** If one feature is "failed attempts" (0 to 20) and another is "bytes sent" (0 to 10⁹), the loss can be vastly more sensitive to one weight than the other: a stretched bowl. **Standardizing features** (subtract the mean, divide by the standard deviation, as in [unit 4](04-distributions-and-correlation.md)) puts them on the same scale and often improves conditioning, though it does not guarantee a perfectly round bowl.

The other fixes change the step itself. **Momentum** acts like a heavy ball rolling downhill: it keeps a running average of past gradients, so the back-and-forth parts cancel and the consistent downhill part builds up. **Adaptive methods** (RMSProp, Adam) scale each weight's step by how large its gradients have been, so steep and flat directions each get a suitable step.

## 4. Convexity: when local minima are global

The hiker's rule finds *a* valley, not necessarily the lowest one. Whether that matters depends on the shape of the land.

A function is **convex** if the straight line (chord) between any two points on its graph lies on or above the graph. For a twice-differentiable function on a convex domain, a positive-semidefinite Hessian everywhere is a test for convexity. For a convex function, every local minimum is global. Gradient descent with a suitable learning rate can converge to a minimizer under additional conditions, such as smoothness and existence of a minimizer; convexity alone does not guarantee convergence from every start.

- Convex: least squares, logistic-regression cross-entropy. No suboptimal local minima.
- Not convex: neural networks. More like an egg carton, with many dips and saddles; the starting point and randomness affect where training ends.

## 5. Stochastic and mini-batch gradient descent

The loss is an average over $n$ samples, so its gradient is an average too: one gradient per sample, averaged. With a million samples, every exact step costs a million gradient computations.

Instead, estimate the average from a uniformly sampled random **mini-batch** of $B$ samples, the way a poll estimates a population from a sample. Under this sampling scheme the gradient estimate is **unbiased**, and for independent samples with finite variance its standard deviation shrinks like $1/\sqrt{B}$ ([unit 5](05-law-of-large-numbers-and-clt.md)). With $n = 1{,}000{,}000$ and $B = 100$, each step uses 10,000 times fewer per-sample gradient computations, and the noise is about one tenth of what a single sample would give. Many cheap, slightly noisy steps can beat a few exact ones; this is how many large models are trained.

One pass through all the data is an **epoch**. $B = 1$ is called **stochastic** gradient descent (SGD), though in practice "SGD" usually means mini-batches.

## 6. Build: logistic regression

A binary classifier should output a probability. Take a linear score and squash it into $(0, 1)$ with the sigmoid:

$$P(y = 1 \mid \mathbf{x}) = \sigma(\mathbf{w}^\top\mathbf{x} + b), \qquad \sigma(z) = \frac{1}{1 + e^{-z}}$$

![The sigmoid curve maps any score z to a probability between 0 and 1, with 0.5 at z = 0](images/sigmoid.svg)

A large positive score means a predicted probability near 1, a large negative one a predicted probability near 0, and $z = 0$ is the 50/50 boundary. The boundary $\mathbf{w}^\top\mathbf{x} + b = 0$ is a straight line (a flat plane in more dimensions).

**Choosing the loss by maximum likelihood.** Each label is a Bernoulli outcome with probability $\hat{y}$. The likelihood of all labels is the product of $\hat{y}$ for the 1s and $1 - \hat{y}$ for the 0s. Maximizing its log is the same as minimizing the mean **cross-entropy** ([unit 6](06-maximum-likelihood.md)):

$$L(\mathbf{w}) = -\frac{1}{n}\sum_i \big[y_i\ln\hat{y}_i + (1 - y_i)\ln(1 - \hat{y}_i)\big]$$

It punishes confident mistakes hard: predicting 0.01 for a true 1 costs $-\ln 0.01 \approx 4.6$, while predicting 0.5 costs 0.69.

**The gradient**, from the chain rule in [unit 15](15-derivatives-and-gradients.md), is error times input, averaged: $\frac{1}{n}X^\top(\sigma(X\mathbf{w}) - \mathbf{y})$ when the design matrix includes a bias column. The loss is convex, so it has no suboptimal local minima, although convergence still depends on the learning rate and data.

**The build.** The exercise puts the pieces together:

1. Standardize both features using the training set's mean and standard deviation, and add a column of ones for the bias $b$.
2. Start at $\mathbf{w} = \mathbf{0}$ and run gradient descent with the gradient above ($\eta = 0.5$, 2,000 steps).
3. Predict 1 when $\hat{y} \ge 0.5$, and measure accuracy on 200 held-out sessions. The target is over 90%.

## Try it

```python
import numpy as np
for eta in (0.05, 0.3, 1.05):
    x = 2.8
    for step in range(5):
        x = x - eta * 2 * x            # gradient of x² is 2x
    print(eta, round(x, 3))            # 1.653, 0.029, -4.509
```

## Back to the question

For this convex logistic-regression objective, gradient descent can find a global optimum when the optimization conditions are satisfied. A sufficiently small step against a nonzero gradient locally lowers the loss by about $\eta\|\nabla f\|^2$. For a positive-definite quadratic bowl with curvature $\lambda$, each step multiplies the error by $1 - \eta\lambda$: near 1 is a crawl, near 0 is fast, and beyond magnitude 1 it diverges. Standardizing the login features often improves conditioning. The exercise targets over 90% held-out accuracy after 2,000 steps; that target is not a recorded result.

## Where it shows up

- **ML:** gradients underpin training many models, from regression to large neural networks. Mini-batches, momentum and Adam are common techniques.
- **Security:** logistic regression is a common, explainable baseline for phishing, malware and fraud scoring. Its weights show which features push the score up, which helps when an analyst asks why an alert fired.

## Must know

> - $\mathbf{w} \leftarrow \mathbf{w} - \eta\nabla f(\mathbf{w})$; for a differentiable function, a sufficiently small step locally lowers $f$ when the gradient is nonzero
> - For a positive-definite quadratic with Hessian $H$, fixed-step gradient descent converges iff $0 < \eta < 2/\lambda_{\max}(H)$
> - Ill-conditioning (large $\lambda_{\max}/\lambda_{\min}$) → zig-zag; standardizing features can help; momentum and Adam can help
> - Convex → every local minimum is global; convergence needs additional assumptions
> - Uniformly sampled mini-batch gradient is unbiased; noise scales like $1/\sqrt{B}$ under independent finite-variance sampling
> - Logistic regression: $\sigma(\mathbf{w}^\top\mathbf{x} + b)$, cross-entropy loss, gradient $X^\top(\hat{\mathbf{y}} - \mathbf{y})/n$

## Common traps

- Not standardizing features and then blaming the learning rate.
- Judging training by accuracy alone. Watch the loss, and test on held-out data.
- Standardizing with statistics from the test set. Fit the mean and standard deviation on the training data only, as the exercise does.
- Expecting the same $\eta$ to work after the loss is rescaled (for example, sum instead of mean): the gradient scales too, and so must $\eta$.
- Applying a quadratic convergence bound to an arbitrary nonconvex objective.

## Self-check

1. With $f(x) = 3x^2$, which learning rates make gradient descent converge?
2. Gradient descent on a linear regression shows the loss rising each step. What is the first thing to change?
3. Why does logistic regression have no suboptimal local minima?
4. On $f(w) = (w - 3)^2$ with $\eta = 0.75$, what is the factor per step, and what does the path look like?
5. A mini-batch of 25 gives gradient estimates that are too noisy. Roughly what batch size halves the noise?

<details><summary>Answers</summary>

1. $f'' = 6$, so $0 < \eta < 2/6 = 1/3$.
2. Lower the learning rate. Also check that the features are standardized.
3. Its cross-entropy loss is convex, so every local minimum is global. That does not by itself guarantee a particular gradient-descent run converges.
4. $1 - 0.75 \times 2 = -0.5$. It jumps to the other side of 3 each step, landing half as far away each time: it still converges.
5. Noise ∝ $1/\sqrt{B}$, so 4 times the batch: 100.

</details>

## Practice

- **Exercise (build 3):** [16_gradient_descent.py](../exercises/16_gradient_descent.py)
- **Problems:** MML ch. 7 end-of-chapter exercises (gradient descent and convexity)
- **Cards:** [anki/cards/16-gradient-descent.yaml](../anki/cards/16-gradient-descent.yaml)

**Sources:** MML ch. 5 and 7. Logistic regression is not covered in MML; its loss and gradient follow from units 6 and 15. The hiker, poll and heavy-ball analogies are original illustrations.
