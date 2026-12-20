# 5. The law of large numbers and the central limit theorem

**Part 1, unit 5.** Follows 18.05 reading 6b (Central Limit Theorem and the Law of Large Numbers). See [sources](../docs/sources.md).

**After this unit you can:** explain why averages settle down as data grows, compute how precise an average is (its standard error), and use the central limit theorem to work out probabilities about sums and averages even when the data isn't normal.

## The question

Login times on a system average 2.0 seconds with a standard deviation of 1.5 seconds, and individual times are very skewed: most are quick, a few are very slow. Over the last 100 logins the average was 2.3 seconds. Is that a sign something changed, or normal wobble?

A single slow login says little. An average of 100 says a lot more, and this unit explains exactly how much more.

## 1. Averages are less random than single values

Roll one die: anything from 1 to 6 is equally likely. Roll ten and average them: getting an average of 1 would need ten 1s in a row, which almost never happens. Averages near 3.5 are far more likely, because high and low rolls tend to cancel.

That's the whole idea of this unit. **Averaging cancels noise.** The rest is making "how much" precise.

Setup: take $n$ independent draws $X_1, \dots, X_n$ from the same distribution, with mean $\mu$ and standard deviation $\sigma$. (Statisticians call this **i.i.d.**: independent and identically distributed.) Their average is the **sample mean**:

$$\bar{X}_n = \frac{X_1 + \cdots + X_n}{n}$$

## 2. How much the average wobbles

Two facts follow directly from [unit 3](03-random-variables.md):

- **Its center is right.** By linearity, $E[\bar{X}_n] = \frac{1}{n}(\mu + \cdots + \mu) = \mu$. The average doesn't drift high or low.
- **Its spread shrinks.** The variance of the sum is $n\sigma^2$ (independent variances add). Dividing by $n$ divides the variance by $n^2$ (scaling rule). So:

$$\operatorname{Var}(\bar{X}_n) = \frac{n\sigma^2}{n^2} = \frac{\sigma^2}{n} \qquad\Longrightarrow\qquad \operatorname{SD}(\bar{X}_n) = \frac{\sigma}{\sqrt{n}}$$

This $\sigma/\sqrt{n}$ is the **standard error**: the typical distance between a sample average and the true mean.

Notice the square root. Going from 1 to 100 readings shrinks the error by a factor of 10, not 100. **To halve the error, you need four times the data.** Precision gets expensive.

## 3. Law of large numbers: the average homes in

As $n$ grows, the standard error $\sigma/\sqrt{n}$ goes to zero, so the sample mean gets as close to $\mu$ as you like. That's the **law of large numbers** (LLN).

![Four runs of die rolls: each running average jumps around at first, then settles at 3.5; dashed bands of ±2 standard errors narrow like 1/√n](images/lln-running-mean.svg)

Each colored line is a separate run of die rolls, tracking the running average. Early on they swing wildly; by a thousand rolls they all hug 3.5, inside a band that narrows like $1/\sqrt{n}$.

This is what makes simulation work. In [unit 1](01-counting-and-probability.md) the birthday probability was estimated by counting how often a repeat appeared in many random groups. The LLN guarantees that frequency approaches the true probability as the number of trials grows.

**A common misreading:** the LLN does not say that after a run of high values, low values become "due" to balance them. The die has no memory. Early luck isn't cancelled out; it's **diluted** by the growing mass of new data.

## 4. Central limit theorem: the average becomes normal

The LLN says where the average ends up. The **central limit theorem** (CLT) says what its random wobble **looks like** along the way: for large $n$, it's normal, whatever the shape of the original data.

$$\bar{X}_n \approx N\!\left(\mu, \frac{\sigma^2}{n}\right) \qquad\text{equivalently}\qquad Z = \frac{\bar{X}_n - \mu}{\sigma/\sqrt{n}} \approx N(0, 1)$$

The same holds for sums: $X_1 + \cdots + X_n \approx N(n\mu,\, n\sigma^2)$.

![Histograms of means of exponential data for n = 1, 2, 10 and 30; the skewed shape becomes a bell matching the red normal curve](images/clt.svg)

The leftmost panel is the original data, an exponential distribution, which is very lopsided. Average 2 values and the shape softens; average 10 and it's nearly a bell; average 30 and it matches the normal curve (red) closely.

**Why does this happen?** A sum of many independent pieces can reach an extreme value only if most pieces are extreme in the same direction, which is unlikely. Middle values can be reached in vastly more ways, because highs and lows can mix in countless combinations. That piling-up in the middle, with symmetric thinning on both sides, is the bell shape. It's also why the normal distribution is everywhere in nature: many quantities are sums of lots of small effects.

**How large is "large"?** About 30 is a common rule of thumb for moderately skewed data. Very skewed data needs more; symmetric data needs fewer.

**What the CLT needs:** independent draws, from the same distribution, with a finite variance. Correlated data (readings from a slowly drifting system) breaks it.

## 5. Worked example

A batch job processes 100 independent requests. Each takes 50 ms on average, with standard deviation 10 ms. How likely is the total to exceed 5.2 seconds?

1. **The total's mean:** $100 \times 50 = 5{,}000$ ms.
2. **The total's standard deviation:** variances add, $100 \times 10^2 = 10{,}000$, so $\sigma = 100$ ms.
3. **The CLT says the total is about normal.** Standardize: $z = (5{,}200 - 5{,}000)/100 = 2$.
4. $P(Z > 2) \approx 0.023$.

About a 2% chance. Note that no assumption about the shape of a single request's time was needed.

## Try it

```python
import numpy as np
rng = np.random.default_rng(1)
means = rng.exponential(1.0, size=(20_000, 30)).mean(axis=1)   # 20,000 averages of 30 skewed values
print(means.mean(), means.std(), 1 / np.sqrt(30))              # about 1, and two matching spreads
```

Plot `means` as a histogram (`import matplotlib.pyplot as plt; plt.hist(means, 60); plt.show()`) and the bell appears, even though each value came from a lopsided distribution.

## Back to the question

Even though single login times are skewed, the CLT says an average of 100 is close to normal, with standard error $1.5/\sqrt{100} = 0.15$ s:

$$z = \frac{2.3 - 2.0}{0.15} = 2, \qquad P(\bar{X} \ge 2.3) \approx 1 - \Phi(2) \approx 0.023$$

An average this high would happen only about 2% of the time if nothing had changed. A single 2.3-second login is unremarkable (it's well within one standard deviation), but an **average** of 100 at that level is a real signal worth investigating. [Unit 7](07-hypothesis-tests-and-confidence-intervals.md) turns this reasoning into a formal test.

## Where it shows up

- **ML:** mini-batch gradients are averages, so their noise shrinks like $1/\sqrt{\text{batch size}}$ ([unit 16](16-gradient-descent.md)). Error bars on test accuracy use the standard error. Training loss on a big dataset approximates the true expected loss because of the LLN.
- **Security:** baselines and thresholds on averaged metrics, such as "alert if the 5-minute mean is 3 standard errors above normal".
- Everything in [unit 7](07-hypothesis-tests-and-confidence-intervals.md) rests on the CLT.

## Must know

> - $E[\bar{X}] = \mu$, $\operatorname{SD}(\bar{X}) = \sigma/\sqrt{n}$ (standard error)
> - 4× the data → half the standard error
> - LLN: $\bar{X}_n \to \mu$; early luck is diluted, not cancelled
> - CLT: $\bar{X}_n \approx N(\mu, \sigma^2/n)$ for large $n$, whatever the original shape; sums $\approx N(n\mu, n\sigma^2)$
> - Needs independent, identically distributed draws with finite variance

## Common traps

- Using $\sigma$ instead of $\sigma/\sqrt{n}$ when the question is about an average.
- Thinking the CLT makes the *data* normal. Only the average (or sum) becomes normal.
- The gambler's fallacy: believing results "even out" because the process remembers.
- Applying it to dependent data.

## Self-check

1. A metric has standard deviation 12. What is the standard error of the mean of 36 readings?
2. How many readings does it take to make that standard error 1?
3. A coin is flipped 100 times. Using the CLT, about how likely is 60 or more heads?

<details><summary>Answers</summary>

1. $12/\sqrt{36} = 2$.
2. $12/\sqrt{n} = 1$ gives $n = 144$.
3. Heads count: mean 50, variance $100 \times 0.25 = 25$, so $\sigma = 5$. $z = (60 - 50)/5 = 2$, so about 0.023.

</details>

## Practice

- **Exercise:** [05_law_of_large_numbers_and_clt.py](../exercises/05_law_of_large_numbers_and_clt.py)
- **Problems:** the 18.05 problem set that goes with reading 6b
- **Cards:** [anki/cards/05-law-of-large-numbers-and-clt.yaml](../anki/cards/05-law-of-large-numbers-and-clt.yaml)

**Sources:** 18.05 reading 6b. The rule of thumb of 30 is a common convention, not a theorem.
