# 7. Hypothesis tests and confidence intervals

**Part 1, unit 7.** Follows 18.05 readings 17a and 17b (The Frequentist School; Null Hypothesis Significance Testing I), 18 and 19 (NHST II and III), 22 (Confidence Intervals Based on Normal Data), 23a (Confidence Intervals: Three Views) and 24 (Bootstrap Confidence Intervals). See [sources](../docs/sources.md).

**After this unit you can:** set up a significance test, compute and interpret a p-value, tell type I from type II errors, build a confidence interval for a mean, and use the bootstrap when no formula fits.

## 1. Significance testing

1. **Null hypothesis $H_0$:** the boring default ("the new model is no better", "traffic is normal").
2. **Alternative $H_A$:** what you'd like to show. It's **one-sided** ($\mu > \mu_0$) or **two-sided** ($\mu \ne \mu_0$).
3. **Test statistic:** a number from the data whose distribution under $H_0$ is known. For a mean with known $\sigma$:
   $$z = \frac{\bar{x} - \mu_0}{\sigma/\sqrt{n}} \sim N(0, 1) \text{ under } H_0 \quad\text{(by the CLT)}$$
4. **Significance level $\alpha$**, chosen before looking (often 0.05). It fixes the **rejection region**.
5. **p-value:** the probability, **assuming $H_0$ is true**, of a statistic at least as extreme as the one observed. Reject $H_0$ if $p \le \alpha$.

![Standard normal null distribution with two-sided rejection region beyond ±1.96 and the one-sided p-value for z = 2.3 shaded](images/p-value.svg)

**Example.** Normal scores have mean 100 and standard deviation 20. A batch of 100 averages 104.6, so $z = 4.6/2 = 2.3$. The two-sided $p = 2(1 - \Phi(2.3)) \approx 0.021 < 0.05$: reject $H_0$.

When $\sigma$ is unknown and estimated by the sample standard deviation $s$, use the **t-statistic** $t = (\bar{x} - \mu_0)/(s/\sqrt{n})$ and the t-distribution with $n - 1$ degrees of freedom. It has heavier tails, and it approaches the normal as $n$ grows.

## 2. Errors and power

| | $H_0$ true | $H_0$ false |
|---|---|---|
| Reject $H_0$ | **Type I error** (false positive), probability $\alpha$ | correct; probability = **power** |
| Don't reject | correct | **Type II error** (false negative), probability $\beta$ |

Power $= 1 - \beta$ grows with sample size, with effect size, and with a larger $\alpha$. In detection terms, $\alpha$ is the false-alarm rate and power is the detection rate, the same trade-off as in [unit 2](02-conditional-probability-and-bayes.md).

**What a p-value is not:** it is not $P(H_0 \text{ is true})$. It's a statement about the data under $H_0$. Running many tests at $\alpha = 0.05$ produces about 1 false positive in 20 null cases. That's the **multiple-comparisons** problem: testing 100 features will "find" about 5 by chance.

## 3. Confidence intervals

A 95% **confidence interval** for $\mu$ with known $\sigma$:

$$\bar{x} \pm 1.96\,\frac{\sigma}{\sqrt{n}}$$

With unknown $\sigma$, use $s$ and the t critical value $t_{0.025,\,n-1}$.

**Meaning:** the *procedure* catches the true $\mu$ 95% of the time. Any one computed interval either contains $\mu$ or doesn't. It is not "a 95% chance that $\mu$ is in this interval" (that's a Bayesian statement; see [unit 8](08-bayesian-inference.md)).

![25 intervals from 25 samples: about 95% cross the true mean, the red ones miss](images/ci-coverage.svg)

**The link to tests:** a two-sided test at level $\alpha$ rejects $\mu_0$ exactly when $\mu_0$ falls outside the $1 - \alpha$ interval.

## 4. The bootstrap

When the statistic has no simple formula (a median, a 95th-percentile latency, an F1 score), **resample the data with replacement** many times, recompute the statistic each time, and take the middle 95% of the results as the interval (the **percentile bootstrap**). It uses the data as a stand-in for the population.

## Where it shows up

- ML: comparing two models on a test set, A/B tests, error bars on metrics, bootstrap intervals for F1 or AUC.
- Security: anomaly thresholds are tests. Every alert rule has a type I rate (false alarms) and a power (detections).

## Must know

> - p-value = $P(\text{statistic this extreme} \mid H_0)$, not $P(H_0 \mid \text{data})$
> - $z = (\bar{x} - \mu_0)/(\sigma/\sqrt{n})$; unknown $\sigma$ → t with $n - 1$ degrees of freedom
> - Type I = false positive (rate α); type II = false negative (β); power = 1 − β
> - 95% CI: $\bar{x} \pm 1.96\,\sigma/\sqrt{n}$; the 95% is about the procedure
> - Many tests → about α of them are false positives
> - Bootstrap: resample with replacement, take percentiles

## Common traps

- Reading "not rejected" as "$H_0$ is true".
- Choosing a one-sided test after seeing which way the data went.
- Confusing statistical significance with a large or important effect: with huge $n$, tiny effects are "significant".

## Self-check

1. With $\sigma = 15$, $n = 36$ and $\bar{x} = 105$, test $H_0: \mu = 100$ two-sided at $\alpha = 0.05$.
2. Give the 95% confidence interval from question 1. Does it contain 100?
3. A detector is tuned to $\alpha = 0.01$ per host per day across 500 hosts. How many false alarms a day should you expect if nothing is wrong?

<details><summary>Answers</summary>

1. $z = 5/2.5 = 2$, so two-sided $p \approx 0.046 < 0.05$: reject.
2. $105 \pm 1.96 \times 2.5 = (100.1, 109.9)$. It does not contain 100, which agrees with the test.
3. $500 \times 0.01 = 5$.

</details>

## Practice

- **Exercise:** [07_hypothesis_tests_and_confidence_intervals.py](../exercises/07_hypothesis_tests_and_confidence_intervals.py)
- **Problems:** the 18.05 problem sets that go with readings 17–19 and 22–24
- **Cards:** [cards/07-hypothesis-tests-and-confidence-intervals.yaml](../cards/07-hypothesis-tests-and-confidence-intervals.yaml)

**Sources:** 18.05 readings 17a, 17b, 18, 19, 22, 23a and 24.
