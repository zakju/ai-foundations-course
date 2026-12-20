# 4. Common distributions, covariance and correlation

**Part 1, unit 4.** Follows 18.05 readings 5c (Gallery of Continuous Random Variables), 4a and 4b (the discrete ones), 7a (Joint Distributions, Independence) and 7b (Covariance and Correlation). See [sources](../docs/sources.md).

**After this unit you can:** recognize which standard distribution fits a situation, recall its mean and variance, standardize a normal variable, and measure and interpret how two quantities move together.

## The question

A server normally sees about 3 failed logins per minute. This minute it saw 10. Is that unusual enough to alert on, or just bad luck?

To answer, you need a **model** of what "normal" looks like: a distribution. A handful of standard distributions cover most real situations, and knowing which one fits is half the work.

## 1. Why a handful of distributions is enough

Most random quantities arise from a few basic stories: counting successes in repeated tries, waiting for something to happen, counting rare events in a time window, or adding up lots of small effects. Each story produces a specific shape. Learn the story, and you know the distribution, its mean and its variance without deriving anything.

![Six distributions: binomial, geometric and Poisson (discrete, bars); uniform, exponential and normal (continuous, curves)](images/distributions.svg)

## 2. The discrete family: counting

### Bernoulli: one yes/no trial

**Story:** one try that succeeds with probability $p$ (a single login attempt that's malicious or not). $X = 1$ for success, 0 for failure.

Mean $p$, variance $p(1-p)$. The variance is largest at $p = 0.5$, when the outcome is hardest to predict.

### Binomial: successes in $n$ tries

**Story:** repeat the same Bernoulli trial $n$ times, independently, and count successes. For example: of 20 scanned hosts, each vulnerable with probability 0.1, how many are vulnerable?

**Building the formula.** For exactly $k$ successes, pick which $k$ of the $n$ trials succeed ($\binom{n}{k}$ ways, from [unit 1](01-counting-and-probability.md)). Each such pattern has probability $p^k(1-p)^{n-k}$ (multiply, by independence). So:

$$P(X = k) = \binom{n}{k}p^k(1-p)^{n-k}$$

**Mean and variance without algebra.** A binomial is a sum of $n$ independent Bernoullis. By linearity ([unit 3](03-random-variables.md)) the mean is $np$, and by independence the variances add: $np(1-p)$.

### Geometric: tries until the first success

**Story:** keep trying until the first success. How many tries does it take? For example: how many password guesses until the first hit, if each has probability $p$?

To first succeed on try $k$, you need $k - 1$ failures then a success: $P(X = k) = (1-p)^{k-1}p$. Mean $1/p$, which matches intuition: with a 1-in-10 chance per try, it takes 10 tries on average.

Careful: some books count **failures before** the first success instead of tries (mean $(1-p)/p$). Check which a problem uses.

### Poisson: rare events in a window

**Story:** events happen independently and at random at a steady average rate $\lambda$ (lambda) per window, such as failed logins per minute, packets per millisecond, or bugs per thousand lines. Count how many fall in one window:

$$P(X = k) = \frac{e^{-\lambda}\lambda^k}{k!}$$

**Where it comes from:** chop the minute into many tiny slices, each with a small chance of an event. That's a binomial with huge $n$ and tiny $p$, and as the slices shrink, the binomial becomes this formula.

A distinctive fact: **mean and variance are both $\lambda$.** If your counts vary much more than their average, the events aren't independent (they come in bursts), and a Poisson model is the wrong baseline.

## 3. The continuous family: measuring

### Uniform: everything equally likely

**Story:** any value between $a$ and $b$ is as likely as any other, such as a random number generator's output, or the position in a cycle when you happen to look. The density is flat at $1/(b-a)$. Mean $(a+b)/2$ (the middle), variance $(b-a)^2/12$.

### Exponential: waiting time

**Story:** the time until the next event in a Poisson stream, such as the gap between two failed logins. Density $f(x) = \lambda e^{-\lambda x}$ for $x \ge 0$. Mean $1/\lambda$: at 3 events per minute, the average gap is 1/3 minute.

**Poisson and exponential describe the same process from two angles.** Count the events in a window: Poisson. Measure the gaps between them: exponential.

**Memoryless:** if you've already waited 5 minutes for the next event, the chance of waiting 2 more is the same as if you had just started. The process doesn't "owe" you an event. $P(X > s + t \mid X > s) = P(X > t)$.

### Normal: sums of many small effects

**Story:** whenever a quantity is the **sum or average of many small independent influences**, it ends up bell-shaped, whatever the influences look like individually. Measurement noise, heights, averaged response times. [Unit 5](05-law-of-large-numbers-and-clt.md) explains why (the central limit theorem). Written $N(\mu, \sigma^2)$, with mean $\mu$ and variance $\sigma^2$.

**Standardizing.** Every normal distribution is the same curve, shifted and stretched. To compare any value to its distribution, measure how many standard deviations it is from the mean:

$$Z = \frac{X - \mu}{\sigma} \qquad Z \sim N(0, 1)$$

A $z$ of 2 means "2 standard deviations above average", whatever the units. Then one table (or one function, $\Phi$) answers every normal question.

| Within | Probability |
|---|---|
| $\mu \pm 1\sigma$ | about 68% |
| $\mu \pm 2\sigma$ | about 95% (exactly 1.96σ for 95%) |
| $\mu \pm 3\sigma$ | about 99.7% |

**Example:** response times are normal with mean 200 ms and standard deviation 20 ms. What share exceed 240 ms? $z = (240 - 200)/20 = 2$. About 95% lie within ±2σ, so 5% lie outside, half above: about 2.5%.

### Summary table

| Distribution | Story | Mean | Variance |
|---|---|---|---|
| Bernoulli($p$) | one yes/no trial | $p$ | $p(1-p)$ |
| Binomial($n, p$) | successes in $n$ independent trials | $np$ | $np(1-p)$ |
| Geometric($p$) | trials until first success | $1/p$ | $(1-p)/p^2$ |
| Poisson($\lambda$) | count of rare events in a window | $\lambda$ | $\lambda$ |
| Uniform($a, b$) | any value equally likely | $(a+b)/2$ | $(b-a)^2/12$ |
| Exponential($\lambda$) | waiting time between events | $1/\lambda$ | $1/\lambda^2$ |
| Normal($\mu, \sigma^2$) | sums and averages | $\mu$ | $\sigma^2$ |

## 4. Two variables at once: covariance and correlation

Often the question is how two quantities relate. Do bytes sent and session length rise together? Does CPU load rise when the error rate does?

A **joint distribution** gives the probabilities of pairs of values. From it you can recover each variable alone (its **marginal**) by adding up over the other. $X$ and $Y$ are **independent** when the joint probabilities are just the products of the marginals.

### Covariance: do they move together?

Take each point $(x, y)$ and ask: is $x$ above its mean, and is $y$ above its mean? If both are above or both below, the product $(x - \mu_X)(y - \mu_Y)$ is positive. If one is above and the other below, it's negative. Average these products:

$$\operatorname{Cov}(X, Y) = E[(X - \mu_X)(Y - \mu_Y)] = E[XY] - E[X]E[Y]$$

Positive covariance: they tend to rise together. Negative: one rises as the other falls. Near zero: no straight-line tendency.

### Correlation: covariance on a fixed scale

Covariance depends on units (bytes × seconds), so its size is hard to read. Dividing by both standard deviations gives a pure number between −1 and 1:

$$\rho = \frac{\operatorname{Cov}(X, Y)}{\sigma_X\,\sigma_Y}$$

![Scatter plots with correlation -0.8, 0 and 0.8, and a U-shaped cloud with correlation near 0 even though y depends on x](images/correlation.svg)

- $\rho = \pm 1$: the points lie exactly on a line.
- $\rho = 0$: no **linear** relationship.

**Uncorrelated does not mean unrelated.** In the fourth panel, $y$ depends completely on $x$ (it's a U-shape), but the left half slopes down and the right half slopes up, so they cancel and $\rho \approx 0$. Correlation only detects straight-line patterns. (Independent variables always have $\rho = 0$, but not the other way round.)

And **correlation is not causation**: two things can rise together because a third thing drives both.

Covariance also completes the variance rule from [unit 3](03-random-variables.md):

$$\operatorname{Var}(X + Y) = \operatorname{Var}(X) + \operatorname{Var}(Y) + 2\operatorname{Cov}(X, Y)$$

If they tend to rise together, the sum swings more; if they tend to offset, it swings less.

## Try it

```python
import numpy as np
rng = np.random.default_rng(0)
counts = rng.poisson(3, size=100_000)       # failed logins per minute
print(counts.mean(), counts.var())          # both about 3
print(np.mean(counts >= 10))                # how often 10 or more happens by chance
```

## Back to the question

Model failed logins per minute as Poisson with $\lambda = 3$. The chance of 10 or more in a minute is about 0.001, roughly once in 900 minutes (about once every 15 hours) by pure chance. So 10 is unusual, but on a busy system watched around the clock it will happen now and then. Whether to alert depends on how many false alarms per day you can tolerate, which is a hypothesis-testing question ([unit 7](07-hypothesis-tests-and-confidence-intervals.md)). And if counts routinely vary far more than their average, the Poisson model itself is wrong: logins come in bursts.

## Where it shows up

- **Security:** Poisson baselines for counts of events, exponential gaps for timing, binomial for "how many of n hosts", normal thresholds on averaged metrics.
- **ML:** normal noise underlies least squares ([unit 12](12-projections-and-least-squares.md)). The covariance matrix is the starting point of PCA ([unit 14](14-svd-and-pca.md)). Correlated features matter for model stability.

## Must know

> - The summary table: which distribution tells which story, plus its mean and variance
> - Binomial = sum of Bernoullis; Poisson = rare events in a window (mean = variance = $\lambda$); exponential = the gaps between them (mean $1/\lambda$)
> - $Z = (X - \mu)/\sigma$; 68–95–99.7; 95% ↔ ±1.96σ
> - $\operatorname{Cov}(X,Y) = E[XY] - E[X]E[Y]$; $\rho = \operatorname{Cov}/(\sigma_X\sigma_Y)$
> - Independent ⇒ uncorrelated, but not the reverse; correlation is not causation

## Common traps

- Using a binomial when trials are not independent or $p$ changes.
- Mixing up the rate $\lambda$ and the mean $1/\lambda$ of an exponential.
- Plugging $\sigma^2$ in where $\sigma$ belongs when standardizing.
- Reading $\rho = 0$ as "no relationship".

## Self-check

1. A server sees 3 failed logins per minute on average. Using a Poisson model, what is the chance of 0 in a given minute?
2. Response times are normal with mean 200 ms and standard deviation 20 ms. About what share are under 160 ms?
3. $\operatorname{Var}(X) = 4$, $\operatorname{Var}(Y) = 9$ and $\rho = 0.5$. Find $\operatorname{Var}(X + Y)$.
4. Twenty independent scans each find a flaw with probability 0.1. What are the mean and the variance of the number of flaws found?

<details><summary>Answers</summary>

1. $e^{-3} \approx 0.050$.
2. 160 is $2\sigma$ below the mean: about 2.5% (exactly $\Phi(-2) \approx 0.023$).
3. $\operatorname{Cov} = 0.5 \times 2 \times 3 = 3$, so $4 + 9 + 6 = 19$.
4. Binomial(20, 0.1): mean 2, variance 1.8.

</details>

## Practice

- **Exercise:** [04_distributions_and_correlation.py](../exercises/04_distributions_and_correlation.py)
- **Problems:** the 18.05 problem sets that go with readings 5c, 7a and 7b
- **Cards:** [anki/cards/04-distributions-and-correlation.yaml](../anki/cards/04-distributions-and-correlation.yaml)

**Sources:** 18.05 readings 4a, 4b, 5c, 7a and 7b. The Poisson distribution, its binomial limit and the Poisson–exponential link are standard results.
