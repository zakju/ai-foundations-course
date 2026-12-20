# 7. Hypothesis tests and confidence intervals

**Part 1, unit 7.** Follows 18.05 readings 17a and 17b (The Frequentist School; Null Hypothesis Significance Testing I), 18 and 19 (NHST II and III), 22 (Confidence Intervals Based on Normal Data), 23a (Confidence Intervals: Three Views) and 24 (Bootstrap Confidence Intervals). See [sources](../docs/sources.md).

**After this unit you can:** decide whether a result is real or plausibly just chance, compute and correctly interpret a p-value, tell the two kinds of error apart, put an honest error bar on an estimate, and use the bootstrap when no formula fits.

## The question

A new model scores 104.6 on a benchmark where the old one averaged 100. Measured over 100 test batches, with a known batch-to-batch standard deviation of 20. Is the new model actually better, or did it just get a lucky draw of batches? And whatever the answer, how precisely do you know the new model's true score?

These are the two classic questions of statistics: **is the effect real** (a hypothesis test) and **how big is it, give or take** (a confidence interval).

## 1. The logic of a test: assume nothing happened, then look for surprise

A hypothesis test works like an argument by contradiction, or like a courtroom: **assume innocence, and convict only if the evidence would be very surprising under that assumption.**

1. **Null hypothesis $H_0$:** the boring explanation, "nothing changed". Here: the new model's true mean is still 100.
2. **Alternative $H_A$:** what you suspect instead. **Two-sided** ($\mu \ne 100$, different in either direction) or **one-sided** ($\mu > 100$, better). Choose it before looking at the data.
3. **Test statistic:** a number that measures how far the data is from what $H_0$ predicts, in units whose distribution under $H_0$ is known. For a mean with known $\sigma$, it's the $z$-score from [unit 5](05-law-of-large-numbers-and-clt.md):
   $$z = \frac{\bar{x} - \mu_0}{\sigma/\sqrt{n}}$$
   By the CLT, if $H_0$ is true, $z$ follows $N(0, 1)$.
4. **Significance level $\alpha$:** how much surprise you require, chosen in advance. Often 0.05: reject $H_0$ only if data this extreme would happen less than 5% of the time under it.
5. **p-value:** the probability, **assuming $H_0$ is true**, of getting a test statistic at least as extreme as the one observed. Small p-value means the data would be surprising if nothing had changed.

**Decision:** if $p \le \alpha$, reject $H_0$ ("statistically significant"). Otherwise, don't reject it.

![Standard normal null distribution with two-sided rejection region beyond ±1.96 and the two-sided p-value for z = 2.3 shaded beyond ±2.3](images/p-value.svg)

The curve shows what $z$ would look like if $H_0$ were true. The orange tails beyond ±1.96 hold 5% of the area: the **rejection region** at $\alpha = 0.05$. The observed $z$ falls inside it, and the red slivers beyond ±2.3 add up to the two-sided p-value.

### Worked through

- $\bar{x} = 104.6$, $\mu_0 = 100$, $\sigma = 20$, $n = 100$.
- Standard error: $20/\sqrt{100} = 2$.
- $z = (104.6 - 100)/2 = 2.3$.
- Two-sided p-value: $2 \times P(Z \ge 2.3) = 2 \times 0.0107 \approx 0.021$.

Since $0.021 < 0.05$, reject $H_0$: a result this far from 100 would happen only about 2% of the time by luck alone.

### When $\sigma$ is unknown

Usually you estimate $\sigma$ from the data, as the sample standard deviation $s$. That adds extra uncertainty, so use the **t-statistic** $t = (\bar{x} - \mu_0)/(s/\sqrt{n})$ and the **t-distribution** with $n - 1$ degrees of freedom. It looks like the normal curve with heavier tails, demanding a bit more evidence for small samples. For large $n$ the two are nearly identical.

## 2. What a p-value is, and isn't

The single most misunderstood number in science. Hold on to the definition:

> **p-value = P(data at least this extreme | $H_0$ true)**

It is **not**:

- the probability that $H_0$ is true. That's $P(H_0 \mid \text{data})$, the reverse conditional. [Unit 2](02-conditional-probability-and-bayes.md) showed those can be wildly different;
- the probability the result is "due to chance";
- a measure of how big or important the effect is. With enormous $n$, a trivially small improvement can have a tiny p-value.

And "not rejected" doesn't mean "$H_0$ is true". It means the data wasn't surprising enough to rule it out, like a "not guilty" verdict that isn't a declaration of innocence.

## 3. Two ways to be wrong

| | $H_0$ actually true | $H_0$ actually false |
|---|---|---|
| **Reject $H_0$** | **Type I error**: false positive. Probability $\alpha$ | correct. Probability = **power** |
| **Don't reject** | correct | **Type II error**: false negative. Probability $\beta$ |

This is exactly the detector trade-off from [unit 2](02-conditional-probability-and-bayes.md): $\alpha$ is the false-alarm rate, and power $= 1 - \beta$ is the detection rate. Lowering $\alpha$ (being stricter) reduces false alarms but misses more real effects.

**Power** rises with more data, a bigger true effect, less noise, or a larger $\alpha$. A study with low power will usually miss real effects, and the few it catches will tend to look exaggerated.

### Many tests, many false positives

At $\alpha = 0.05$, each test of a true null has a 5% chance of a false positive. Test 100 features that truly don't matter, and about **5 will look significant by chance**. This **multiple-comparisons** problem is behind many results that later fail to replicate. Fixes: make $\alpha$ stricter (Bonferroni: use $\alpha/m$ for $m$ tests), or confirm on fresh data.

## 4. Confidence intervals: an estimate with an error bar

A test gives a yes/no answer. Often more useful: a range of plausible values for the true mean.

Start from the CLT: $\bar{x}$ lands within $1.96$ standard errors of $\mu$ about 95% of the time. Flip that around: $\mu$ is within $1.96$ standard errors of $\bar{x}$ about 95% of the time. So the **95% confidence interval** is

$$\bar{x} \pm 1.96\,\frac{\sigma}{\sqrt{n}}$$

For the model: $104.6 \pm 1.96 \times 2 = (100.7,\ 108.5)$. The true score is plausibly anywhere from about 101 to 108.5.

### What "95% confidence" means

This is subtle. The **procedure** captures the true value 95% of the time. Any **one** interval, once computed, either contains $\mu$ or doesn't; there's no randomness left.

![25 intervals from 25 samples: about 95% cross the true mean, the red ones miss](images/ci-coverage.svg)

Each line is the interval from a different random sample. Most cross the dashed true mean; about 1 in 20 misses (red). You never know whether yours is one of the misses. That's the price of 95%.

(A statement like "95% probability that $\mu$ is in this range" is a Bayesian credible interval, from [unit 8](08-bayesian-inference.md).)

### Tests and intervals agree

A two-sided test at level $\alpha$ rejects $\mu_0$ **exactly** when $\mu_0$ lies outside the $1 - \alpha$ confidence interval. The interval (100.7, 108.5) excludes 100, matching the rejection above. In practice the interval is more informative: it says not just "different" but "by roughly how much".

## 5. The bootstrap: error bars without a formula

The formulas above work for means. What about the median response time, a 95th-percentile latency, or a model's F1 score? There's often no neat formula for their standard error.

The **bootstrap** gets one by simulation, using the data itself as a stand-in for the population:

1. **Resample:** draw $n$ values from your $n$ data points, **with replacement** (some appear twice, some not at all).
2. **Recompute** the statistic on that resample.
3. **Repeat** thousands of times.
4. The middle 95% of those recomputed values is the **percentile bootstrap interval**.

**Why it works:** the spread of the statistic across resamples imitates its spread across real new samples, because the data is the best available picture of the population.

## Try it

Watch 95% coverage happen:

```python
import numpy as np
rng = np.random.default_rng(0)
hits = 0
for _ in range(10_000):
    xbar = rng.normal(10, 2, 25).mean()
    hits += abs(xbar - 10) <= 1.96 * 2 / 5
print(hits / 10_000)   # about 0.95
```

## Back to the question

The new model is better: $z = 2.3$, two-sided $p \approx 0.021 < 0.05$. And its true score is, with 95% confidence, between about 100.7 and 108.5. The improvement is real but could be anywhere from tiny to substantial; more test batches would narrow it.

## Where it shows up

- **ML:** comparing two models on a test set, A/B tests, error bars on metrics, bootstrap intervals for F1 or AUC, and the multiple-comparisons trap when trying many features or hyperparameters.
- **Security:** every alert threshold is a test. Each rule has a type I rate (false alarms) and a power (detections), and running thousands of rules is a multiple-comparisons problem.

## Must know

> - Test logic: assume $H_0$, measure surprise; reject if $p \le \alpha$
> - p-value = $P(\text{statistic this extreme} \mid H_0)$, not $P(H_0 \mid \text{data})$, and not effect size
> - $z = (\bar{x} - \mu_0)/(\sigma/\sqrt{n})$; unknown $\sigma$ → t with $n - 1$ degrees of freedom
> - Type I = false positive (rate α); type II = false negative (β); power = 1 − β
> - 95% CI: $\bar{x} \pm 1.96\,\sigma/\sqrt{n}$; the 95% is about the procedure
> - A test rejects $\mu_0$ exactly when it's outside the matching interval
> - Many tests → about α of them are false positives
> - Bootstrap: resample with replacement, take percentiles

## Common traps

- Reading "not rejected" as "$H_0$ is true".
- Choosing a one-sided test after seeing which way the data went.
- Confusing statistical significance with a large or important effect.
- Saying "95% chance the true value is in this interval".

## Self-check

1. With $\sigma = 15$, $n = 36$ and $\bar{x} = 105$, test $H_0: \mu = 100$ two-sided at $\alpha = 0.05$.
2. Give the 95% confidence interval from question 1. Does it contain 100?
3. A detector is tuned to $\alpha = 0.01$ per host per day across 500 hosts. How many false alarms a day should you expect if nothing is wrong?

<details><summary>Answers</summary>

1. Standard error $15/6 = 2.5$, so $z = 5/2.5 = 2$. Two-sided $p \approx 0.046 < 0.05$: reject.
2. $105 \pm 1.96 \times 2.5 = (100.1, 109.9)$. It does not contain 100, which agrees with the test.
3. $500 \times 0.01 = 5$.

</details>

## Practice

- **Exercise:** [07_hypothesis_tests_and_confidence_intervals.py](../exercises/07_hypothesis_tests_and_confidence_intervals.py)
- **Problems:** the 18.05 problem sets that go with readings 17–19 and 22–24
- **Cards:** [anki/cards/07-hypothesis-tests-and-confidence-intervals.yaml](../anki/cards/07-hypothesis-tests-and-confidence-intervals.yaml)

**Sources:** 18.05 readings 17a, 17b, 18, 19, 22, 23a and 24. The benchmark numbers are an illustration.
