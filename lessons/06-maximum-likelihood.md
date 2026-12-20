# 6. Maximum likelihood estimation

**Part 1, unit 6.** Follows 18.05 readings 10a (Introduction to Statistics) and 10b (Maximum Likelihood Estimates). See [sources](../docs/sources.md).

**After this unit you can:** write the likelihood of a parameter given data, find the maximum likelihood estimate by calculus or by a search, and explain why the loss functions used to train ML models are negative log-likelihoods in disguise.

## The question

A model has to be fitted to data. Spam filters, linear regression, neural networks: all of them have parameters that are chosen by looking at examples. But what does "the best parameters" even mean? And why is the usual loss for regression the **squared** error, and the usual loss for classification something called **cross-entropy**?

One principle answers all of this: choose the parameters that make the data you actually saw as likely as possible.

## 1. From probability to statistics

Units 1–5 went in one direction: **know the model, predict the data.** "If a coin is fair, how likely are 7 heads in 10 flips?"

Statistics goes the other way: **see the data, infer the model.** "7 heads came up in 10 flips. What is the coin's chance of heads, $p$?"

An **estimator** is a rule that turns data into a guess for a parameter. "Use the fraction of heads" is an estimator. The question is how to find good rules, especially for complicated models where intuition runs out.

## 2. The likelihood: how well does each parameter explain the data?

Here's the idea. Try a candidate value, say $p = 0.5$, and ask: **if this were the true value, how probable would the observed data be?** Then try $p = 0.7$, $p = 0.9$, and so on. Some values make the data look ordinary; others make it look like a fluke. Prefer the ones that make it look ordinary.

For 7 heads and 3 tails in a particular order:

| Candidate $p$ | Probability of this data: $p^7(1-p)^3$ |
|---|---|
| 0.5 | 0.00098 |
| 0.7 | 0.00222 |
| 0.9 | 0.00048 |

$p = 0.7$ explains the data best of the three.

That function of the parameter is the **likelihood**:

$$L(\theta) = P(\text{data} \mid \theta) = \prod_{i=1}^{n} f(x_i \mid \theta) \quad\text{(for independent data)}$$

where $\theta$ (theta) stands for whatever parameter you're estimating, and $\prod$ means multiply. The product comes from independence: the chance of all the data is the product of the chances of each point.

The **maximum likelihood estimate** (MLE), $\hat{\theta}$ ("theta hat"), is the value that makes $L$ as large as possible.

**One subtlety:** the likelihood is **not** "the probability that $\theta$ is the true value". It's the probability of the data, viewed as a function of $\theta$. It doesn't add up to 1 over $\theta$. Getting a real probability for $\theta$ needs a prior belief, which is [unit 8](08-bayesian-inference.md).

## 3. Use the log-likelihood instead

Products of many small numbers are awkward: they're hard to differentiate, and with thousands of data points they **underflow** (a computer rounds them to zero). The fix is to take logarithms, which turn products into sums:

$$\ell(\theta) = \ln L(\theta) = \sum_{i=1}^{n} \ln f(x_i \mid \theta)$$

Because $\ln$ is always increasing, whatever $\theta$ makes $L$ biggest also makes $\ln L$ biggest. The peak doesn't move.

![Likelihood p^7(1-p)^3 peaks at p = 0.7; the log-likelihood peaks at the same p](images/likelihood.svg)

## 4. Finding the maximum

**The recipe:**

1. Write the log-likelihood $\ell(\theta)$.
2. Set its derivative to zero: $d\ell/d\theta = 0$. (At the top of a hill, the slope is flat; see [unit 15](15-derivatives-and-gradients.md) for derivatives.)
3. Solve for $\theta$.
4. Check that it's a maximum, and check the edges of the allowed range.

If the equation can't be solved by hand, maximize numerically: evaluate $\ell$ on a grid of values and take the best, or climb the hill step by step (gradient ascent, the mirror of [unit 16](16-gradient-descent.md)'s gradient descent).

### Worked example: the coin

Data: $k$ heads in $n$ flips. Likelihood $L(p) = p^k(1-p)^{n-k}$.

1. $\ell(p) = k\ln p + (n-k)\ln(1-p)$
2. $\ell'(p) = \dfrac{k}{p} - \dfrac{n-k}{1-p} = 0$
3. Multiply through: $k(1-p) = (n-k)p$, so $k = np$, and $\hat{p} = k/n$.

The MLE is the fraction of heads: 0.7 for 7 of 10. That's what intuition said, and it's reassuring that the principle agrees. The value of MLE is that the same recipe keeps working where intuition doesn't.

### Worked example: waiting times

Gaps between failed logins (in minutes) are 2, 5, 3 and 6, and are modeled as exponential with rate $\lambda$ ([unit 4](04-distributions-and-correlation.md)): $f(x) = \lambda e^{-\lambda x}$.

1. $\ell(\lambda) = \sum (\ln\lambda - \lambda x_i) = n\ln\lambda - \lambda\sum x_i$
2. $\ell'(\lambda) = n/\lambda - \sum x_i = 0$
3. $\hat{\lambda} = n/\sum x_i = 1/\bar{x}$

Here $\bar{x} = 4$, so $\hat{\lambda} = 0.25$ events per minute. Again sensible: an average gap of 4 minutes means a rate of one every 4 minutes.

### Standard results

| Model | Data | MLE |
|---|---|---|
| Bernoulli($p$) | $k$ successes in $n$ | $\hat{p} = k/n$ |
| Exponential($\lambda$) | waiting times | $\hat{\lambda} = 1/\bar{x}$ |
| Normal($\mu, \sigma^2$) | measurements | $\hat{\mu} = \bar{x}$, $\hat{\sigma}^2 = \frac{1}{n}\sum(x_i - \bar{x})^2$ |
| Uniform($0, b$) | values | $\hat{b} = \max x_i$ |

Two notes on the table:

- **Uniform:** the likelihood is $1/b^n$, which grows as $b$ shrinks, but $b$ can't be smaller than the largest observation. So the peak sits at the edge, $b = \max x_i$, where the derivative isn't zero. That's why step 4 of the recipe says to check the edges.
- **Normal variance:** the MLE divides by $n$. It comes out slightly too small on average (**biased**), because deviations are measured from $\bar{x}$, which sits closer to the data than the true mean does. The usual "sample variance" divides by $n - 1$ to correct this. With lots of data the difference is negligible.

## 5. Why machine learning cares: losses are negative log-likelihoods

Training a model means **minimizing a loss**. Maximizing $\ell$ is the same as minimizing $-\ell$, so every MLE problem is a loss-minimization problem with loss $-\ell$. The two most common losses come from exactly this:

**Squared error comes from normal noise.** Suppose $y = \text{prediction} + \text{noise}$, with normal noise. The density of each point contains $e^{-(y_i - \hat{y}_i)^2/2\sigma^2}$. Taking the log and flipping the sign leaves, apart from constants,

$$-\ell \propto \sum_i (y_i - \hat{y}_i)^2$$

which is the sum of squared errors. So least squares ([unit 12](12-projections-and-least-squares.md)) **is** maximum likelihood under normal noise.

**Cross-entropy comes from yes/no outcomes.** If a classifier predicts probability $\hat{p}_i$ that example $i$ is positive, and the truth is $y_i \in \{0, 1\}$, the Bernoulli log-likelihood is $\sum [y_i\ln\hat{p}_i + (1-y_i)\ln(1-\hat{p}_i)]$. Flip the sign and you have the **cross-entropy** or **log loss** used by logistic regression ([unit 16](16-gradient-descent.md)) and neural network classifiers.

## Try it

Find the coin's MLE by brute force, with no calculus:

```python
import numpy as np
p = np.linspace(0.01, 0.99, 99)
loglik = 7 * np.log(p) + 3 * np.log(1 - p)
print(p[np.argmax(loglik)])   # 0.7
```

## Back to the question

"Best parameters" means the parameters under which the observed data is most probable. Squared error is the loss you get from that principle when noise is normal, and cross-entropy is the loss you get when outcomes are yes/no. Training a model by minimizing either one is maximum likelihood estimation.

## Must know

> - Likelihood: $L(\theta) = \prod f(x_i \mid \theta)$; maximize $\ell = \sum \ln f(x_i \mid \theta)$ instead
> - Recipe: $d\ell/d\theta = 0$, solve, check it's a maximum and check the edges
> - $\hat{p} = k/n$; $\hat{\lambda} = 1/\bar{x}$; $\hat{\mu} = \bar{x}$; $\hat{\sigma}^2$ divides by $n$
> - Likelihood is not a probability distribution over $\theta$
> - Squared error ↔ normal noise; cross-entropy ↔ Bernoulli

## Common traps

- Forgetting the $(n-k)\ln(1-p)$ term, so only the successes count.
- Treating the likelihood as $P(\theta \mid \text{data})$.
- Setting a derivative to zero when the maximum sits at an edge, as in Uniform($0, b$).

## Self-check

1. Times between failed logins (in minutes) are 1, 3 and 2. What is the MLE of the exponential rate?
2. Write the log-likelihood for Poisson($\lambda$) counts $x_1, \dots, x_n$ and find $\hat{\lambda}$.
3. Why does maximizing $\ln L$ give the same answer as maximizing $L$?

<details><summary>Answers</summary>

1. $\bar{x} = 2$, so $\hat{\lambda} = 0.5$ per minute.
2. $\ell = \sum(x_i \ln\lambda - \lambda - \ln x_i!)$. $\ell' = \sum x_i/\lambda - n = 0$ gives $\hat{\lambda} = \bar{x}$.
3. $\ln$ is strictly increasing, so it keeps the order of values, and the maximum stays at the same $\theta$.

</details>

## Practice

- **Exercise:** [06_maximum_likelihood.py](../exercises/06_maximum_likelihood.py)
- **Problems:** the 18.05 problem set that goes with readings 10a and 10b
- **Cards:** [anki/cards/06-maximum-likelihood.yaml](../anki/cards/06-maximum-likelihood.yaml)

**Sources:** 18.05 readings 10a and 10b. The loss-function link is in MML ch. 8 (When Models Meet Data) and ch. 9 (Linear Regression).
