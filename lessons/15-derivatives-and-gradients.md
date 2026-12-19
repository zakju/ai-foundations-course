# 15. Derivatives, gradients and the chain rule

**Part 3, unit 15.** Follows MML ch. 5 (Differentiation of Univariate Functions; Partial Differentiation and Gradients; Gradients of Vector-Valued Functions; Useful Identities for Computing Gradients; Backpropagation and Automatic Differentiation; Higher-Order Derivatives). See [sources](../docs/sources.md).

**After this unit you can:** take partial derivatives, compute the gradient of common ML functions in vector form, apply the multivariable chain rule (backpropagation), and check any gradient numerically.

## 1. One variable, quickly

The derivative $f'(x)$ is the slope of the tangent: how much $f$ changes per unit change in $x$. Rules to have ready:

| Rule | Form |
|---|---|
| power | $(x^n)' = nx^{n-1}$ |
| exp and log | $(e^x)' = e^x$, $(\ln x)' = 1/x$ |
| product | $(fg)' = f'g + fg'$ |
| chain | $(f(g(x)))' = f'(g(x))\,g'(x)$ |
| sigmoid $\sigma(z) = 1/(1+e^{-z})$ | $\sigma'(z) = \sigma(z)(1 - \sigma(z))$ |

At a minimum or maximum, $f' = 0$. The second derivative tells which: $f'' > 0$ is a valley.

## 2. Partial derivatives and the gradient

For $f(x_1, \dots, x_n)$, the partial derivative $\partial f/\partial x_i$ treats every other variable as a constant. The **gradient** collects them:

$$\nabla f = \left(\frac{\partial f}{\partial x_1}, \dots, \frac{\partial f}{\partial x_n}\right)$$

- $\nabla f$ points in the direction of **steepest increase**, and its length is that rate.
- It is **perpendicular to the contour lines** (level sets).
- $-\nabla f$ is steepest descent, the basis of [unit 16](16-gradient-descent.md).
- $\nabla f = \mathbf{0}$ at a minimum, a maximum or a saddle point.

![Contours of f(x,y) = x² + 3y² with gradient arrows (red) perpendicular to the contours and pointing uphill, and negative gradients (blue) pointing downhill](images/gradient-contour.svg)

## 3. Gradients in vector form

These identities cover most of ML (with $\mathbf{x}$, $\mathbf{w}$ as column vectors):

| $f$ | $\nabla f$ |
|---|---|
| $\mathbf{a}^\top\mathbf{x}$ | $\mathbf{a}$ |
| $\mathbf{x}^\top A\mathbf{x}$ | $(A + A^\top)\mathbf{x}$, which is $2A\mathbf{x}$ if $A$ is symmetric |
| $\|\mathbf{x}\|^2$ | $2\mathbf{x}$ |
| $\frac{1}{n}\|X\mathbf{w} - \mathbf{y}\|^2$ | $\frac{2}{n}X^\top(X\mathbf{w} - \mathbf{y})$ |
| mean cross-entropy of $\sigma(X\mathbf{w})$ | $\frac{1}{n}X^\top(\sigma(X\mathbf{w}) - \mathbf{y})$ |

Setting the squared-error gradient to zero gives $X^\top X\mathbf{w} = X^\top\mathbf{y}$, the normal equations of [unit 12](12-projections-and-least-squares.md) reached by calculus.

The **Jacobian** of a vector function $\mathbf{f}: \mathbb{R}^n \to \mathbb{R}^m$ is the $m \times n$ matrix of all partial derivatives. The **Hessian** is the matrix of second derivatives of a scalar function. A positive definite Hessian ([unit 13](13-eigenvalues-and-eigenvectors.md)) means a local minimum.

## 4. The chain rule and backpropagation

A model is a chain of simple steps. The derivative of the loss with respect to an early parameter is the **product of the local derivatives along the chain**:

![Computation graph x, w → z = w·x + b → ŷ = σ(z) → L; values flow forward, and derivatives flow backward as a product of local derivatives](images/chain-rule-graph.svg)

$$\frac{\partial L}{\partial \mathbf{w}} = \frac{\partial L}{\partial \hat{y}}\cdot\frac{\partial \hat{y}}{\partial z}\cdot\frac{\partial z}{\partial \mathbf{w}}$$

**Backpropagation** computes these products from the loss backward, reusing each intermediate result, so the cost is about one extra forward pass. **Automatic differentiation** (PyTorch, JAX) does this mechanically.

For logistic regression with cross-entropy, the factors cancel neatly: $\partial L/\partial z = \hat{y} - y$, so $\partial L/\partial \mathbf{w} = (\hat{y} - y)\,\mathbf{x}$.

## 5. Check any gradient numerically

$$\frac{\partial f}{\partial x_i} \approx \frac{f(\mathbf{x} + h\mathbf{e}_i) - f(\mathbf{x} - h\mathbf{e}_i)}{2h}, \quad h \approx 10^{-6}$$

Compare this with the analytic gradient. A mismatch means a bug, and it's the standard first test for any hand-written gradient.

## Must know

> - $\nabla f$ = vector of partials; points uphill, perpendicular to contours; $\mathbf{0}$ at stationary points
> - $\nabla(\mathbf{a}^\top\mathbf{x}) = \mathbf{a}$; $\nabla(\mathbf{x}^\top A\mathbf{x}) = (A + A^\top)\mathbf{x}$
> - MSE gradient: $\frac{2}{n}X^\top(X\mathbf{w} - \mathbf{y})$; log-loss gradient: $\frac{1}{n}X^\top(\sigma(X\mathbf{w}) - \mathbf{y})$
> - $\sigma' = \sigma(1 - \sigma)$
> - Chain rule = product of local derivatives; backprop runs it from the loss backward
> - Gradient check: central differences

## Common traps

- Shape mistakes: the gradient has the shape of the parameter. Check $X^\top(\cdot)$ against $(\cdot)X$.
- Dropping the $A^\top$ in $\nabla(\mathbf{x}^\top A\mathbf{x})$ when $A$ isn't symmetric.
- Assuming $\nabla f = \mathbf{0}$ means a minimum. It could be a saddle.

## Self-check

1. Find $\nabla f$ for $f(x, y) = x^2y + 3y$ at $(1, 2)$.
2. Find $\nabla_\mathbf{w}$ of $\|\mathbf{w}\|^2 + \mathbf{c}^\top\mathbf{w}$.
3. For $L = (\sigma(wx) - y)^2$, write $dL/dw$ with the chain rule.

<details><summary>Answers</summary>

1. $(2xy,\; x^2 + 3) = (4, 4)$.
2. $2\mathbf{w} + \mathbf{c}$.
3. $2(\sigma(wx) - y)\cdot\sigma(wx)(1 - \sigma(wx))\cdot x$.

</details>

## Practice

- **Exercise:** [15_derivatives_and_gradients.py](../exercises/15_derivatives_and_gradients.py)
- **Problems:** MML ch. 5 end-of-chapter exercises
- **Cards:** [cards/15-derivatives-and-gradients.yaml](../cards/15-derivatives-and-gradients.yaml)

**Sources:** MML ch. 5.
