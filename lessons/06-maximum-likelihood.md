# 6. Maximum likelihood estimation

**Part 1, unit 6.** Follows 18.05 readings 10a (Introduction to Statistics) and 10b (Maximum Likelihood Estimates). See [sources](../docs/sources.md).

**After this unit you can:** write the likelihood of a parameter given data, find the maximum likelihood estimate by calculus or by a grid search, and see why the usual ML loss functions are negative log-likelihoods.

## 1. From probability to statistics

Probability goes from a known model to data: "if $p = 0.5$, how likely are 7 heads?" Statistics goes the other way: "7 heads came up in 10 flips; what is $p$?"

An **estimator** is a rule that turns data into a guess for a parameter. Maximum likelihood is the most widely used rule.

## 2. The likelihood

For data $x_1, \dots, x_n$ and parameter $\theta$, the **likelihood** is the probability (or density) of the observed data, viewed as a function of $\theta$:

$$L(\theta) = P(\text{data} \mid \theta) = \prod_{i=1}^{n} f(x_i \mid \theta) \quad\text{(independent data)}$$

The **maximum likelihood estimate** (MLE) $\hat{\theta}$ is the $\theta$ that makes the observed data most probable.

The likelihood is **not** a probability distribution over $\theta$. It need not integrate to 1. Turning it into one needs a prior, which is [unit 8](08-bayesian-inference.md).

## 3. Use the log-likelihood

Products are awkward, and they underflow on a computer. The logarithm turns them into sums and has its peak in the same place:

$$\ell(\theta) = \ln L(\theta) = \sum_i \ln f(x_i \mid \theta)$$

![Likelihood p^7(1-p)^3 peaks at p = 0.7; the log-likelihood peaks at the same p](images/likelihood.svg)

**The recipe:** write $\ell(\theta)$, set $d\ell/d\theta = 0$, solve, and check that it's a maximum. If there's no closed form, maximize numerically (grid search, or gradient ascent from [unit 16](16-gradient-descent.md)).

## 4. Standard results

| Model | Data | MLE |
|---|---|---|
| Bernoulli($p$) | $k$ successes in $n$ | $\hat{p} = k/n$ |
| Exponential($\lambda$) | waiting times | $\hat{\lambda} = 1/\bar{x}$ |
| Normal($\mu, \sigma^2$) | measurements | $\hat{\mu} = \bar{x}$, $\hat{\sigma}^2 = \frac{1}{n}\sum(x_i - \bar{x})^2$ |
| Uniform($0, b$) | values | $\hat{b} = \max x_i$ (the peak sits at an endpoint, so calculus doesn't find it) |

**Derivation (Bernoulli).** $\ell(p) = k\ln p + (n-k)\ln(1-p)$. Setting $\ell'(p) = k/p - (n-k)/(1-p) = 0$ gives $\hat{p} = k/n$.

The normal MLE for $\sigma^2$ divides by $n$, so it's slightly **biased** (too small on average). The usual sample variance divides by $n - 1$ to fix that. With lots of data the difference vanishes.

## 5. Why ML cares

Minimizing a loss function is usually maximizing a likelihood:

- **Squared-error loss** = negative log-likelihood under normal noise. That's why least squares ([unit 12](12-projections-and-least-squares.md)) is an MLE.
- **Cross-entropy (log loss)** = negative log-likelihood of a Bernoulli or categorical model. That's what logistic regression and neural network classifiers minimize ([unit 16](16-gradient-descent.md)).

## Must know

> - $L(\theta) = \prod f(x_i \mid \theta)$; maximize $\ell = \sum \ln f(x_i \mid \theta)$ instead
> - Recipe: $d\ell/d\theta = 0$, solve, check it's a maximum
> - $\hat{p} = k/n$; $\hat{\lambda} = 1/\bar{x}$; $\hat{\mu} = \bar{x}$; $\hat{\sigma}^2$ divides by $n$
> - Likelihood is not a distribution over $\theta$
> - Squared error ↔ normal noise; cross-entropy ↔ Bernoulli

## Common traps

- Forgetting the $(n-k)\ln(1-p)$ term, so only the successes count.
- Treating the likelihood as $P(\theta \mid \text{data})$.
- Setting a derivative to zero when the maximum sits at an endpoint, as in Uniform($0, b$).

## Self-check

1. Times between failed logins (in minutes) are 2, 5, 3 and 6. What is the MLE of the exponential rate?
2. Write the log-likelihood for Poisson($\lambda$) counts $x_1, \dots, x_n$ and find $\hat{\lambda}$.
3. Why does maximizing $\ln L$ give the same answer as maximizing $L$?

<details><summary>Answers</summary>

1. $\bar{x} = 4$, so $\hat{\lambda} = 0.25$ per minute.
2. $\ell = \sum(x_i \ln\lambda - \lambda - \ln x_i!)$. $\ell' = \sum x_i/\lambda - n = 0$ gives $\hat{\lambda} = \bar{x}$.
3. $\ln$ is strictly increasing, so it keeps the order of values and the maximum stays at the same $\theta$.

</details>

## Practice

- **Exercise:** [06_maximum_likelihood.py](../exercises/06_maximum_likelihood.py)
- **Problems:** the 18.05 problem set that goes with readings 10a and 10b
- **Cards:** [cards/06-maximum-likelihood.yaml](../cards/06-maximum-likelihood.yaml)

**Sources:** 18.05 readings 10a and 10b. The loss-function link is in MML ch. 8 (When Models Meet Data) and ch. 9 (Linear Regression).
