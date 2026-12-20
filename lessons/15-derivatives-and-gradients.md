# 15. Derivatives, gradients and the chain rule

**Part 3, unit 15.** Follows MML ch. 5 (Differentiation of Univariate Functions; Partial Differentiation and Gradients; Gradients of Vector-Valued Functions; Useful Identities for Computing Gradients; Backpropagation and Automatic Differentiation; Higher-Order Derivatives). See [sources](../docs/sources.md).

**After this unit you can:** explain a derivative as a zoomed-in slope, take partial derivatives, compute the gradient of common ML functions in vector form, apply the chain rule through a model (backpropagation), and check any gradient numerically.

## The question

A phishing detector scores an email with one feature, $x$ = the number of links, and outputs a probability: $\hat{y} = \sigma(wx)$, where $\sigma$ is the sigmoid ([unit 16](16-gradient-descent.md) covers it in full). Right now $w = 0$, so every email gets $\hat{y} = 0.5$. An email with $x = 2$ links turns out to be phishing ($y = 1$), and the model's loss on it is $L = -\ln\hat{y} = -\ln 0.5 \approx 0.693$.

Should $w$ go up or down to lower that loss, and by roughly how much does the loss drop per unit change in $w$? Training a model is nothing more than answering this question for every weight, millions of times. The answer is a derivative.

## 1. The derivative: the slope seen up close

Zoom in far enough on any smooth curve and it looks like a straight line. The **derivative** $f'(x)$ is the slope of that line: how much $f$ changes per unit change in $x$, right at that point.

![A curve with secant lines through x and x + h that tilt toward the tangent as h shrinks; the tangent has slope f′(x), and the slope is zero at the bottom of the valley](images/tangent-slope.svg)

To measure it, take a second point a small step $h$ away and compute the rise over the run (a **secant**). Shrink $h$, and the secant tilts into the tangent:

$$f'(x) = \lim_{h \to 0}\frac{f(x + h) - f(x)}{h}$$

**Worked example.** $f(x) = x^2$ at $x = 3$:

$$\frac{(3 + h)^2 - 9}{h} = \frac{6h + h^2}{h} = 6 + h \;\to\; 6$$

So near $x = 3$, each small step to the right raises $f$ by about 6 times the step. The same algebra at a general $x$ gives $2x + h \to 2x$, which is the power rule for $n = 2$.

| Rule | Form | Why, in one line |
|---|---|---|
| power | $(x^n)' = nx^{n-1}$ | expanding $(x + h)^n$, only the $nx^{n-1}h$ term survives the division by $h$ |
| exp and log | $(e^x)' = e^x$, $(\ln x)' = 1/x$ | $e^x$ grows at a rate equal to its size; $\ln$ undoes it |
| product | $(fg)' = f'g + fg'$ | a rectangle with growing sides gains a strip along each side |
| chain | $(f(g(x)))' = f'(g(x))\,g'(x)$ | rates multiply through a chain (section 4) |
| sigmoid | $\sigma'(z) = \sigma(z)(1 - \sigma(z))$ | chain rule on $(1 + e^{-z})^{-1}$, then simplify |

**Where the slope is zero.** At the bottom of a valley (or top of a hill) the tangent is flat: $f' = 0$. The **second derivative** $f''$, the slope of the slope, says which: $f'' > 0$ means the slope is increasing, so the curve bends upward like a cup, and the flat point is a minimum.

## 2. Many inputs: partial derivatives and the gradient

A model has many weights, so the loss is a function of many variables. Picture it as a landscape: the weights are the position on a map and the loss is the height.

A **partial derivative** $\partial f/\partial x_i$ asks: if only $x_i$ moves, holding every other variable fixed, what is the slope? Take the ordinary derivative and treat the other variables as constants.

The **gradient** collects all the partials into one vector:

$$\nabla f = \left(\frac{\partial f}{\partial x_1}, \dots, \frac{\partial f}{\partial x_n}\right)$$

**Worked example.** $f(x, y) = x^2 + 3y^2$ at $(1, 1)$: $\partial f/\partial x = 2x = 2$ and $\partial f/\partial y = 6y = 6$, so $\nabla f = (2, 6)$. Moving in $y$ raises $f$ three times as fast as moving in $x$.

![Contours of f(x,y) = x² + 3y² with gradient arrows (red) perpendicular to the contours and pointing uphill, and negative gradients (blue) pointing downhill](images/gradient-contour.svg)

### Why the gradient points straight uphill

Step a tiny distance in some direction given by a unit vector $\mathbf{u}$. Each coordinate contributes its own slope times how far it moved, so the change in $f$ per unit step is

$$\frac{\partial f}{\partial x_1}u_1 + \dots + \frac{\partial f}{\partial x_n}u_n = \nabla f \cdot \mathbf{u} = \|\nabla f\|\cos\theta$$

using the dot product from [unit 9](09-vectors-and-matrices.md), where $\theta$ is the angle between $\mathbf{u}$ and $\nabla f$. This is largest when $\theta = 0$. So:

- $\nabla f$ points in the direction of **steepest increase**, and its length is that steepest rate.
- $-\nabla f$ ($\theta = 180°$) is **steepest descent**, the basis of [unit 16](16-gradient-descent.md).
- Along a contour line, $f$ doesn't change, so $\nabla f \cdot \mathbf{u} = 0$ there: the gradient is **perpendicular to the contours**, as in the picture.
- $\nabla f = \mathbf{0}$ at any flat point: a minimum, a maximum or a **saddle** (section 5).

## 3. Gradients in vector form

Writing a gradient one coordinate at a time is slow. A few identities, each checked by writing out the sum, cover most of ML ($\mathbf{x}$, $\mathbf{w}$ are column vectors):

| $f$ | $\nabla f$ | Check by writing it out |
|---|---|---|
| $\mathbf{a}^\top\mathbf{x}$ | $\mathbf{a}$ | $a_1x_1 + \dots + a_nx_n$; the partial in $x_i$ is $a_i$ |
| $\|\mathbf{x}\|^2$ | $2\mathbf{x}$ | $x_1^2 + \dots + x_n^2$; the partial in $x_i$ is $2x_i$ |
| $\mathbf{x}^\top A\mathbf{x}$ | $(A + A^\top)\mathbf{x}$, which is $2A\mathbf{x}$ if $A$ is symmetric | $x_i$ appears in row $i$ and column $i$ of $\sum_{jk} A_{jk}x_jx_k$ |
| $\frac{1}{n}\|X\mathbf{w} - \mathbf{y}\|^2$ | $\frac{2}{n}X^\top(X\mathbf{w} - \mathbf{y})$ | derived below |
| mean cross-entropy of $\sigma(X\mathbf{w})$ | $\frac{1}{n}X^\top(\sigma(X\mathbf{w}) - \mathbf{y})$ | section 4, then averaged |

**Deriving the squared-error gradient.** Let $\mathbf{r} = X\mathbf{w} - \mathbf{y}$ be the residuals ([unit 12](12-projections-and-least-squares.md)). The loss is $\frac{1}{n}\sum_i r_i^2$. Changing weight $w_j$ changes each residual $r_i$ by $X_{ij}$ per unit, and each $r_i^2$ by $2r_i$ per unit change in $r_i$. Adding up: $\partial L/\partial w_j = \frac{2}{n}\sum_i X_{ij}r_i$, which is entry $j$ of $\frac{2}{n}X^\top\mathbf{r}$.

**Worked example.** $X = \begin{bmatrix}1 & 1\\1 & 2\end{bmatrix}$, $\mathbf{y} = (1, 2)$, $\mathbf{w} = (0, 0)$, $n = 2$. Then $\mathbf{r} = (-1, -2)$ and $\nabla L = \frac{2}{2}X^\top\mathbf{r} = (-3, -5)$. Both partials are negative, so raising either weight lowers the loss, the second one faster.

Setting the squared-error gradient to zero gives $X^\top X\mathbf{w} = X^\top\mathbf{y}$: the normal equations of [unit 12](12-projections-and-least-squares.md), reached by calculus instead of geometry. Two routes, one answer.

**Shape rule:** the gradient always has the same shape as the thing it is taken with respect to. $\mathbf{w}$ has one entry per feature, so $X^\top\mathbf{r}$ (features × samples times samples) is the right shape, and $\mathbf{r}^\top X$ would be its transpose. When unsure, check the shapes.

## 4. The chain rule and backpropagation

**Gears.** If gear A turns 2 times for each turn of gear B, and B turns 3 times for each turn of gear C, then A turns $2 \times 3 = 6$ times for each turn of C. Rates through a chain multiply. That is the whole chain rule.

A model is a chain of simple steps. Weights produce a score, the score becomes a probability, the probability becomes a loss:

![Computation graph x, w → z = w·x + b → ŷ = σ(z) → L; values flow forward, and derivatives flow backward as a product of local derivatives](images/chain-rule-graph.svg)

$$\frac{\partial L}{\partial w} = \frac{\partial L}{\partial \hat{y}}\cdot\frac{\partial \hat{y}}{\partial z}\cdot\frac{\partial z}{\partial w}$$

Each factor is a **local derivative**: one small step, easy on its own.

**Worked example: why logistic regression's gradient is so clean.** With cross-entropy $L = -[y\ln\hat{y} + (1 - y)\ln(1 - \hat{y})]$ ([unit 6](06-maximum-likelihood.md)):

1. $\dfrac{\partial L}{\partial \hat{y}} = -\dfrac{y}{\hat{y}} + \dfrac{1 - y}{1 - \hat{y}}$
2. $\dfrac{\partial \hat{y}}{\partial z} = \hat{y}(1 - \hat{y})$ (the sigmoid rule)
3. Multiply: $-y(1 - \hat{y}) + (1 - y)\hat{y} = \hat{y} - y$. The messy fractions cancel.
4. $\dfrac{\partial z}{\partial w} = x$, so $\dfrac{\partial L}{\partial w} = (\hat{y} - y)\,x$.

Read it in words: the gradient is the **prediction error times the input**. A confident correct prediction ($\hat{y} \approx y$) barely moves the weight; a confident wrong one moves it a lot.

**Backpropagation** computes these products starting from the loss and working backward, saving each intermediate product so it is reused by every earlier weight instead of recomputed. The total cost is about one extra forward pass, whether the model has ten weights or ten billion. **Automatic differentiation** (PyTorch, JAX) builds the graph and runs this mechanically.

## 5. Curvature: the Hessian

The gradient is the slope; the **Hessian** is the matrix of second derivatives, $H_{ij} = \partial^2 f/\partial x_i\partial x_j$, which describes how the surface bends. For a vector-valued function $\mathbf{f}: \mathbb{R}^n \to \mathbb{R}^m$, the first-derivative analogue is the **Jacobian**, the $m \times n$ matrix of all partial derivatives.

At a flat point ($\nabla f = \mathbf{0}$), the eigenvalues of the Hessian ([unit 13](13-eigenvalues-and-eigenvectors.md)) tell what kind it is:

- all positive (positive definite): bends up in every direction, a **minimum**;
- all negative: a **maximum**;
- mixed signs: a **saddle**, like $f = x^2 - y^2$ at the origin, which is a minimum along $x$ and a maximum along $y$.

For $f = x^2 + 3y^2$, the Hessian is $\begin{bmatrix}2 & 0\\0 & 6\end{bmatrix}$: both eigenvalues are positive, so the origin is a minimum. The ratio 6 : 2 also decides how fast gradient descent gets there ([unit 16](16-gradient-descent.md)).

## 6. Check any gradient numerically

Hand-derived gradients are easy to get wrong, and a wrong gradient still trains, just badly. The definition from section 1 gives a check that needs no calculus. Nudge one coordinate both ways:

$$\frac{\partial f}{\partial x_i} \approx \frac{f(\mathbf{x} + h\mathbf{e}_i) - f(\mathbf{x} - h\mathbf{e}_i)}{2h}, \quad h \approx 10^{-6}$$

The two-sided (central) version cancels the first error term, so it is far more accurate than the one-sided secant. Compare it with the analytic gradient; a mismatch beyond about $10^{-6}$ (relative) means a bug. It is the standard first test for any hand-written gradient, and the unit 15 exercise uses it.

## Try it

```python
import numpy as np
sigmoid = lambda z: 1 / (1 + np.exp(-z))
x, y = 2.0, 1.0
loss = lambda w: -np.log(sigmoid(w * x))     # y = 1, so only the first term
w, h = 0.0, 1e-6
numeric = (loss(w + h) - loss(w - h)) / (2 * h)
analytic = (sigmoid(w * x) - y) * x          # error times input
print(numeric, analytic)                      # both about -1.0
print(loss(0.0) - loss(0.01))                 # actual drop for a 0.01 step: about 0.00995
```

## Back to the question

By the chain rule, $\partial L/\partial w = (\hat{y} - y)\,x = (0.5 - 1) \times 2 = -1$. The slope is negative, so **raising $w$ lowers the loss**, by about 1 per unit of $w$ for small steps: moving $w$ from 0 to 0.01 drops the loss from 0.6931 to 0.6832, a drop of 0.00995. The detector should weigh links more heavily. Taking that step, recomputing the slope and stepping again is gradient descent, the subject of [unit 16](16-gradient-descent.md).

## Where it shows up

- **ML:** every trained model, from linear regression to large neural networks, is trained by gradients computed with the chain rule. The Hessian's eigenvalues govern how fast training converges.
- **Security:** gradients of a classifier with respect to its *input* show which features most change the score. That is the basis of explanations for a detection, and also of adversarial examples that nudge malware or phishing past a model.

## Must know

> - Derivative = slope when zoomed in: $\lim_{h\to 0}(f(x + h) - f(x))/h$
> - $\nabla f$ = vector of partials; points uphill (rate $\|\nabla f\|$), perpendicular to contours; $\mathbf{0}$ at flat points
> - $\nabla(\mathbf{a}^\top\mathbf{x}) = \mathbf{a}$; $\nabla\|\mathbf{x}\|^2 = 2\mathbf{x}$; $\nabla(\mathbf{x}^\top A\mathbf{x}) = (A + A^\top)\mathbf{x}$
> - MSE gradient: $\frac{2}{n}X^\top(X\mathbf{w} - \mathbf{y})$; log-loss gradient: $\frac{1}{n}X^\top(\sigma(X\mathbf{w}) - \mathbf{y})$
> - $\sigma' = \sigma(1 - \sigma)$; for sigmoid + cross-entropy, $\partial L/\partial z = \hat{y} - y$
> - Chain rule = product of local derivatives; backprop runs it from the loss backward
> - Hessian eigenvalues at a flat point: all positive = minimum, mixed = saddle
> - Gradient check: central differences

## Common traps

- Shape mistakes: the gradient has the shape of the parameter. Check $X^\top(\cdot)$ against $(\cdot)X$.
- Dropping the $A^\top$ in $\nabla(\mathbf{x}^\top A\mathbf{x})$ when $A$ isn't symmetric.
- Assuming $\nabla f = \mathbf{0}$ means a minimum. It could be a saddle.
- Forgetting that a partial derivative holds the *other* variables fixed: in $x^2y$, the partial in $x$ is $2xy$, not $2x$.

## Self-check

1. Find $\nabla f$ for $f(x, y) = x^2y + 3y$ at $(1, 2)$.
2. Find $\nabla_\mathbf{w}$ of $\|\mathbf{w}\|^2 + \mathbf{c}^\top\mathbf{w}$.
3. For $L = (\sigma(wx) - y)^2$, write $dL/dw$ with the chain rule.
4. At $(1, 1)$, $\nabla f = (2, 6)$. In which unit direction does $f$ not change at all, to first order?
5. A detector has $\hat{y} = 0.9$ on an email that is legitimate ($y = 0$), with feature $x = 3$. What is $\partial L/\partial w$ for cross-entropy, and which way should $w$ move?

<details><summary>Answers</summary>

1. $(2xy,\; x^2 + 3) = (4, 4)$.
2. $2\mathbf{w} + \mathbf{c}$.
3. $2(\sigma(wx) - y)\cdot\sigma(wx)(1 - \sigma(wx))\cdot x$.
4. Perpendicular to the gradient: $(3, -1)/\sqrt{10}$ (or its opposite), since $(2, 6)\cdot(3, -1) = 0$. That is the direction of the contour line.
5. $(\hat{y} - y)\,x = 0.9 \times 3 = 2.7$. Positive, so $w$ should go down.

</details>

## Practice

- **Exercise:** [15_derivatives_and_gradients.py](../exercises/15_derivatives_and_gradients.py)
- **Problems:** MML ch. 5 end-of-chapter exercises
- **Cards:** [anki/cards/15-derivatives-and-gradients.yaml](../anki/cards/15-derivatives-and-gradients.yaml)

**Sources:** MML ch. 5. The gear analogy and the phishing example are original illustrations.
