# 3. Random variables, expected value and variance

**Part 1, unit 3.** Follows 18.05 readings 4a, 4b, 5a, 5b, 5d and 6a (discrete and continuous random variables, expected value, variance). See [sources](../docs/sources.md).

**After this unit you can:** describe a random variable by its PMF, PDF or CDF, compute its expected value and variance, and use the rules for sums and scaling.

## 1. Random variables

A **random variable** $X$ assigns a number to each outcome, such as the sum of two dice, the bytes in a packet, or the time until the next login.

- **Discrete** $X$ (countable values) has a **probability mass function** (PMF): $p(x) = P(X = x)$, which sums to 1.
- **Continuous** $X$ has a **probability density function** (PDF) $f(x)$, and probability is the **area** under it: $P(a \le X \le b) = \int_a^b f(x)\,dx$. For a continuous variable, $P(X = x) = 0$, and $f(x)$ can be greater than 1.
- Both have a **cumulative distribution function** (CDF): $F(x) = P(X \le x)$. It rises from 0 to 1 and never decreases. For a continuous variable, $f = F'$.

![PMF and CDF of the sum of two dice: the PMF peaks at 7 with 6/36; the CDF steps up to 1](images/pmf-cdf.svg)

## 2. Expected value

The **expected value** (mean) is the probability-weighted average, the balance point of the distribution:

$$E[X] = \sum_x x\,p(x) \qquad\text{or}\qquad E[X] = \int x\,f(x)\,dx$$

For a function of $X$: $E[h(X)] = \sum_x h(x)\,p(x)$. Don't compute the distribution of $h(X)$ first.

**Linearity** always holds, even for dependent variables:

$$E[aX + b] = a\,E[X] + b \qquad E[X + Y] = E[X] + E[Y]$$

## 3. Variance and standard deviation

Variance measures spread around the mean:

$$\operatorname{Var}(X) = E[(X - \mu)^2] = E[X^2] - (E[X])^2$$

The **standard deviation** $\sigma = \sqrt{\operatorname{Var}(X)}$ is in the same units as $X$.

| Rule | Holds when |
|---|---|
| $\operatorname{Var}(aX + b) = a^2 \operatorname{Var}(X)$ | always (shifting doesn't change spread) |
| $\operatorname{Var}(X + Y) = \operatorname{Var}(X) + \operatorname{Var}(Y)$ | $X$ and $Y$ are **independent** (in general, add $2\operatorname{Cov}(X, Y)$; see [unit 4](04-distributions-and-correlation.md)) |

**Example.** One fair die: $E[X] = 3.5$ and $E[X^2] = 91/6$, so $\operatorname{Var}(X) = 91/6 - 12.25 = 35/12$. For the sum of two dice, the means add to 7 and the variances add to $35/6$ by independence. No need to list all 36 outcomes.

## 4. Changing variables

If $Y = h(X)$ with $h$ increasing, work through the CDF: $F_Y(y) = P(h(X) \le y) = F_X(h^{-1}(y))$. Then differentiate to get the PDF. Example: if $X \sim \text{Uniform}(0,1)$, then $Y = -\ln(X)/\lambda$ is exponential with rate $\lambda$. This is how random-number generators turn uniform numbers into other distributions (**inverse transform sampling**).

## Where it shows up

- ML: a model's loss is an expected value over the data. The bias–variance trade-off is about $E$ and $\operatorname{Var}$ of an estimator.
- Security: expected loss = probability × impact, as in risk scoring.

## Must know

> - PMF sums to 1; PDF integrates to 1 and gives probability as area; CDF $F(x) = P(X \le x)$
> - $E[X] = \sum x\,p(x)$ or $\int x f(x)\,dx$; linearity always holds
> - $\operatorname{Var}(X) = E[X^2] - (E[X])^2$; $\operatorname{Var}(aX+b) = a^2\operatorname{Var}(X)$
> - Variances add only for independent (more exactly, uncorrelated) variables

## Common traps

- Reading a PDF value as a probability.
- $\operatorname{Var}(2X) = 4\operatorname{Var}(X)$, not $2\operatorname{Var}(X)$.
- $\operatorname{Var}(X - Y)$ for independent variables is $\operatorname{Var}(X) + \operatorname{Var}(Y)$. Variances never subtract.
- Assuming $E[h(X)] = h(E[X])$. In general it isn't: $E[X^2] \ne (E[X])^2$.

## Self-check

1. $X$ takes 0, 1 and 2 with probabilities 0.5, 0.3 and 0.2. Find $E[X]$ and $\operatorname{Var}(X)$.
2. $f(x) = 2x$ on $[0, 1]$. Find $P(X \le 0.5)$ and $E[X]$.
3. $\operatorname{Var}(X) = 4$. Find $\operatorname{Var}(3X - 7)$ and the standard deviation of $3X - 7$.

<details><summary>Answers</summary>

1. $E[X] = 0.3 + 0.4 = 0.7$. $E[X^2] = 0.3 + 0.8 = 1.1$, so $\operatorname{Var}(X) = 1.1 - 0.49 = 0.61$.
2. $F(0.5) = 0.5^2 = 0.25$. $E[X] = \int_0^1 2x^2\,dx = 2/3$.
3. $9 \times 4 = 36$, so the standard deviation is 6.

</details>

## Practice

- **Exercise:** [03_random_variables.py](../exercises/03_random_variables.py)
- **Problems:** the 18.05 problem sets that go with readings 4–6
- **Cards:** [cards/03-random-variables.yaml](../cards/03-random-variables.yaml)

**Sources:** 18.05 readings 4a, 4b, 5a, 5b, 5d and 6a.
