# 4. Common distributions, covariance and correlation

**Part 1, unit 4.** Follows 18.05 readings 5c (Gallery of Continuous Random Variables), 4a and 4b (the discrete ones), 7a (Joint Distributions, Independence) and 7b (Covariance and Correlation). See [sources](../docs/sources.md).

**After this unit you can:** pick the right distribution for a situation, recall its mean and variance, standardize a normal variable, and compute and interpret covariance and correlation.

## 1. The gallery

![Six distributions: binomial, geometric and Poisson (discrete, bars); uniform, exponential and normal (continuous, curves)](images/distributions.svg)

| Distribution | Models | PMF / PDF | Mean | Variance |
|---|---|---|---|---|
| Bernoulli($p$) | one yes/no trial | $P(1) = p$ | $p$ | $p(1-p)$ |
| Binomial($n, p$) | successes in $n$ independent trials | $\binom{n}{k}p^k(1-p)^{n-k}$ | $np$ | $np(1-p)$ |
| Geometric($p$) | trials until the first success | $(1-p)^{k-1}p$, $k \ge 1$ | $1/p$ | $(1-p)/p^2$ |
| Poisson($\lambda$) | count of rare events in a window | $e^{-\lambda}\lambda^k / k!$ | $\lambda$ | $\lambda$ |
| Uniform($a, b$) | "any value equally likely" | $1/(b-a)$ | $(a+b)/2$ | $(b-a)^2/12$ |
| Exponential($\lambda$) | waiting time between random events | $\lambda e^{-\lambda x}$, $x \ge 0$ | $1/\lambda$ | $1/\lambda^2$ |
| Normal($\mu, \sigma^2$) | sums and averages, measurement noise | $\frac{1}{\sigma\sqrt{2\pi}}e^{-(x-\mu)^2/2\sigma^2}$ | $\mu$ | $\sigma^2$ |

The geometric distribution has two conventions: counting trials (above) or counting failures before the success (mean $(1-p)/p$). Check which one a problem uses.

**Memoryless:** the exponential (and geometric) distribution doesn't care how long you've already waited: $P(X > s + t \mid X > s) = P(X > t)$.

**Poisson and exponential go together.** If events arrive at a rate $\lambda$ per second, the count in $t$ seconds is Poisson($\lambda t$), and the gaps between events are Exponential($\lambda$).

## 2. The normal distribution

**Standardize** to use one table or function: $Z = (X - \mu)/\sigma \sim N(0, 1)$, with CDF $\Phi$.

| Within | Probability |
|---|---|
| $\mu \pm 1\sigma$ | about 68% |
| $\mu \pm 2\sigma$ | about 95% (exactly 1.96σ for 95%) |
| $\mu \pm 3\sigma$ | about 99.7% |

Sums of independent normal variables are normal, and their means and variances add.

## 3. Joint distributions, covariance and correlation

For two variables, a **joint distribution** gives $P(X = x, Y = y)$, or a joint density. The **marginals** come from summing (or integrating) out the other variable. $X$ and $Y$ are **independent** when the joint distribution is the product of the marginals.

**Covariance** measures whether two variables move together:

$$\operatorname{Cov}(X, Y) = E[(X - \mu_X)(Y - \mu_Y)] = E[XY] - E[X]E[Y]$$

**Correlation** rescales it to $[-1, 1]$:

$$\rho = \frac{\operatorname{Cov}(X, Y)}{\sigma_X\,\sigma_Y}$$

![Scatter plots with correlation -0.8, 0 and 0.8, and a U-shaped cloud with correlation near 0 even though y depends on x](images/correlation.svg)

- Independent implies $\rho = 0$, but **$\rho = 0$ does not imply independent.** Correlation only detects *linear* relationships, as the U-shape shows.
- $\operatorname{Var}(X + Y) = \operatorname{Var}(X) + \operatorname{Var}(Y) + 2\operatorname{Cov}(X, Y)$.
- Correlation is not causation.

## Where it shows up

- Security: Poisson counts of logins or packets per minute are the classic baseline for flagging spikes. Exponential gaps model time between events.
- ML: normal noise underlies least squares ([unit 12](12-projections-and-least-squares.md)). The covariance matrix is the starting point of PCA ([unit 14](14-svd-and-pca.md)). Correlated features matter for model stability.

## Must know

> - The table above: which distribution models what, plus its mean and variance
> - Poisson: mean = variance = $\lambda$; exponential mean $1/\lambda$; the two describe the same process
> - $Z = (X - \mu)/\sigma$; 68–95–99.7; 95% ↔ ±1.96σ
> - $\operatorname{Cov}(X,Y) = E[XY] - E[X]E[Y]$; $\rho = \operatorname{Cov}/(\sigma_X\sigma_Y)$
> - Independent ⇒ uncorrelated, but not the reverse

## Common traps

- Using a binomial when trials are not independent or $p$ changes.
- Mixing up the rate $\lambda$ and the mean $1/\lambda$ of an exponential.
- Plugging $\sigma^2$ in where $\sigma$ belongs when standardizing.

## Self-check

1. A server sees 3 failed logins per minute on average. Using a Poisson model, what is the chance of 0 in a given minute?
2. Response times are normal with mean 200 ms and standard deviation 20 ms. About what share are over 240 ms?
3. $\operatorname{Var}(X) = 4$, $\operatorname{Var}(Y) = 9$ and $\rho = 0.5$. Find $\operatorname{Var}(X + Y)$.
4. Twenty independent scans each find a flaw with probability 0.1. What are the mean and the variance of the number of flaws found?

<details><summary>Answers</summary>

1. $e^{-3} \approx 0.050$.
2. 240 is $2\sigma$ above the mean. About 2.5% (half of the 5% outside ±2σ; exactly $1 - \Phi(2) \approx 0.023$).
3. $\operatorname{Cov} = 0.5 \times 2 \times 3 = 3$, so $4 + 9 + 6 = 19$.
4. Binomial(20, 0.1): mean 2, variance 1.8.

</details>

## Practice

- **Exercise:** [04_distributions_and_correlation.py](../exercises/04_distributions_and_correlation.py)
- **Problems:** the 18.05 problem sets that go with readings 5c, 7a and 7b
- **Cards:** [cards/04-distributions-and-correlation.yaml](../cards/04-distributions-and-correlation.yaml)

**Sources:** 18.05 readings 4a, 4b, 5c, 7a and 7b. The Poisson distribution and the Poisson–exponential link are standard results.
