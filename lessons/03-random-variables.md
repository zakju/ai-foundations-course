# 3. Random variables, expected value and variance

**Part 1, unit 3.** Follows 18.05 readings 4a, 4b, 5a, 5b, 5d and 6a (discrete and continuous random variables, expected value, variance). See [sources](../docs/sources.md).

**After this unit you can:** describe a random quantity by its PMF, PDF or CDF, compute its expected value and variance, and use the shortcuts for sums and scaling instead of listing every outcome.

## The question

A security team estimates that each of 4 independent systems has a 10% yearly chance of a breach costing \$50,000, and otherwise costs nothing. What is the **expected** yearly loss across all four? And how much might the real loss **vary** from that, which is what a budget actually has to survive?

The first number is an expected value; the second is a standard deviation. This unit builds both from scratch.

## 1. Random variables: putting a number on each outcome

Units 1 and 2 worked with events: things that happen or don't. Often what you care about is a **number** that depends on chance: the total of two dice, the bytes in the next packet, the seconds until the next login, the dollars lost this year.

A **random variable** $X$ is a rule that gives a number to each outcome. Before the experiment, $X$ is uncertain; after it, $X$ has a value. Capital $X$ means the random quantity; lowercase $x$ means a particular value it could take.

To describe $X$ fully, you need its **distribution**: which values are possible, and how likely each is. There are two kinds.

### Discrete: a list of values, each with a probability

If $X$ takes separate values you could list (0, 1, 2, ...), its **probability mass function** (PMF) gives each value's probability:

$$p(x) = P(X = x)$$

The probabilities must add to 1, because something must happen.

**Example: the sum of two dice.** There are 36 equally likely pairs. Six of them sum to 7 ((1,6), (2,5), ..., (6,1)), so $p(7) = 6/36$. Only one sums to 2, so $p(2) = 1/36$. Drawn as bars, these make a triangle peaking at 7.

### Continuous: a curve, where area is probability

Some quantities can take any value in a range: a waiting time could be 2.31 seconds or 2.3107 seconds. There are infinitely many possible values, so the chance of hitting any one exactly is 0. Instead, the distribution is described by a **probability density function** (PDF) $f(x)$, a curve where **probability is area under the curve**:

$$P(a \le X \le b) = \int_a^b f(x)\,dx$$

Think of it like a map of population density: the density at one point isn't a number of people, but density times area is. In the same way, $f(x)$ is not a probability (it can even be bigger than 1); $f(x)$ times a small width is.

### The CDF: one description for both

The **cumulative distribution function** (CDF) answers "what's the chance $X$ is at most $x$?":

$$F(x) = P(X \le x)$$

It starts at 0 on the far left, climbs to 1 on the far right, and never goes down. For a discrete variable it climbs in steps; for a continuous one it climbs smoothly, and its slope is the PDF ($f = F'$). The CDF is handy for "between" questions: $P(a < X \le b) = F(b) - F(a)$.

![PMF and CDF of the sum of two dice: the PMF peaks at 7 with 6/36; the CDF steps up to 1](images/pmf-cdf.svg)

## 2. Expected value: the long-run average

If you rolled two dice thousands of times and averaged the totals, you'd get very close to 7. That long-run average is the **expected value** (or **mean**), $E[X]$, often written $\mu$ (mu).

To compute it without simulating, weight each value by how often it occurs:

$$E[X] = \sum_x x\,p(x) \qquad\text{(discrete)} \qquad\qquad E[X] = \int x\,f(x)\,dx \qquad\text{(continuous)}$$

**Picture:** draw the PMF as weights on a ruler, with weight $p(x)$ at position $x$. The expected value is where the ruler **balances**.

**Worked example: one die.** Each face has probability 1/6:

$$E[X] = 1\cdot\tfrac16 + 2\cdot\tfrac16 + 3\cdot\tfrac16 + 4\cdot\tfrac16 + 5\cdot\tfrac16 + 6\cdot\tfrac16 = \tfrac{21}{6} = 3.5$$

Note that 3.5 is never actually rolled. The expected value is an average, not a likely single result.

### Linearity: the shortcut that saves the most work

Expected values follow two rules that make most problems short:

$$E[aX + b] = a\,E[X] + b \qquad\qquad E[X + Y] = E[X] + E[Y]$$

The first says that if you double every value and add 10, the average doubles and gains 10. That's obvious once said. The second is the powerful one: **the mean of a sum is the sum of the means, always**, even if $X$ and $Y$ depend on each other.

**Example:** the sum of two dice has expected value $3.5 + 3.5 = 7$. No need to list 36 pairs.

### Expected value of a function

To find the average of $X^2$, or of any $h(X)$, weight $h(x)$ by the original probabilities:

$$E[h(X)] = \sum_x h(x)\,p(x)$$

Warning: in general, $E[h(X)] \ne h(E[X])$. The average of the squares is not the square of the average. For one die, $E[X^2] = (1 + 4 + 9 + 16 + 25 + 36)/6 = 91/6 \approx 15.17$, while $(E[X])^2 = 12.25$. That gap turns out to be exactly the variance.

## 3. Variance: how spread out it is

Two quantities can have the same mean and behave very differently. A server whose response time is always 200 ms and one that's 50 ms or 350 ms at random both average 200 ms, but only one is predictable.

![Two bell curves with the same mean: the narrow one has standard deviation 1, the wide one 3](images/variance-spread.svg)

**Variance** measures the typical squared distance from the mean:

$$\operatorname{Var}(X) = E\big[(X - \mu)^2\big]$$

Why squared? Plain distances would cancel (above and below the mean would add to zero). Squaring makes every deviation count as positive, and it punishes big deviations more than small ones.

The squared units are awkward (dollars²), so the **standard deviation** $\sigma = \sqrt{\operatorname{Var}(X)}$ brings it back to the original units. A rough reading: most values fall within a couple of standard deviations of the mean.

**The computing shortcut.** Expanding the square gives an easier formula:

$$\operatorname{Var}(X) = E[X^2] - (E[X])^2$$

"Mean of the square minus square of the mean." For one die: $91/6 - 3.5^2 = 35/12 \approx 2.92$, so $\sigma \approx 1.71$.

### Rules for variance

| Rule | Why |
|---|---|
| $\operatorname{Var}(X + b) = \operatorname{Var}(X)$ | shifting every value doesn't change the spread |
| $\operatorname{Var}(aX) = a^2\operatorname{Var}(X)$ | doubling every value doubles each distance, which quadruples each squared distance |
| $\operatorname{Var}(X + Y) = \operatorname{Var}(X) + \operatorname{Var}(Y)$ **if independent** | independent ups and downs partly cancel, but on average their squared sizes add |

The last rule needs independence (more exactly, no correlation; [unit 4](04-distributions-and-correlation.md) gives the general version). Note also that for independent variables, $\operatorname{Var}(X - Y)$ is $\operatorname{Var}(X) + \operatorname{Var}(Y)$ too: subtracting an uncertain amount adds uncertainty, it never removes it.

**Example:** two dice. Variances add: $35/12 + 35/12 = 35/6$, so $\sigma \approx 2.42$.

## 4. Changing variables (briefly)

If you know the distribution of $X$ and set $Y = h(X)$, you can find $Y$'s distribution through the CDF. One famous use: if $U$ is uniform between 0 and 1, then $Y = -\ln(U)/\lambda$ follows an exponential distribution ([unit 4](04-distributions-and-correlation.md)). This is how computers turn plain random numbers into any distribution they need. It's called **inverse transform sampling**: apply the inverse of the target's CDF to a uniform random number.

## Try it

Compare the formulas with a simulation:

```python
import numpy as np
rolls = np.random.default_rng(0).integers(1, 7, size=(100_000, 2)).sum(axis=1)
print(rolls.mean(), rolls.var())   # about 7 and 5.83 (= 35/6)
```

## Back to the question

Let $X_i$ be the loss from system $i$: \$50,000 with probability 0.1, else 0.

- **Expected loss per system:** $E[X_i] = 50{,}000 \times 0.1 = 5{,}000$. By linearity, all four: $4 \times 5{,}000 =$ **\$20,000**.
- **Variance per system:** $E[X_i^2] = 50{,}000^2 \times 0.1 = 2.5 \times 10^8$, so $\operatorname{Var}(X_i) = 2.5 \times 10^8 - 5{,}000^2 = 2.25 \times 10^8$. The systems are independent, so variances add: $9 \times 10^8$, and $\sigma = $ **\$30,000**.

The standard deviation is bigger than the mean. Most years cost nothing (the chance that no system is breached is $0.9^4 \approx 66\%$), but a bad year costs \$50,000 or more. Budgeting only for the \$20,000 average would miss the point. Expected value says what happens on average; variance says how much any one year can surprise you.

## Where it shows up

- **ML:** a model's loss is an expected value over the data. The bias–variance trade-off is about the expected value and variance of a model's predictions.
- **Security:** expected loss = probability × impact, as in risk scoring. Variance is the case for insurance and reserves.

## Must know

> - PMF sums to 1; PDF integrates to 1 and gives probability as area; CDF $F(x) = P(X \le x)$
> - $E[X] = \sum x\,p(x)$ or $\int x f(x)\,dx$: the balance point; linearity always holds
> - $\operatorname{Var}(X) = E[X^2] - (E[X])^2$; $\sigma = \sqrt{\operatorname{Var}}$
> - $\operatorname{Var}(aX+b) = a^2\operatorname{Var}(X)$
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
2. $F(0.5) = \int_0^{0.5} 2x\,dx = 0.5^2 = 0.25$. $E[X] = \int_0^1 2x^2\,dx = 2/3$.
3. $9 \times 4 = 36$ (the −7 doesn't matter), so the standard deviation is 6.

</details>

## Practice

- **Exercise:** [03_random_variables.py](../exercises/03_random_variables.py)
- **Problems:** the 18.05 problem sets that go with readings 4–6
- **Cards:** [anki/cards/03-random-variables.yaml](../anki/cards/03-random-variables.yaml)

**Sources:** 18.05 readings 4a, 4b, 5a, 5b, 5d and 6a. The breach-cost numbers are an illustration.
