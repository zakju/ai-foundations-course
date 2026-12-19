# 8. Bayesian inference

**Part 1, unit 8.** Follows 18.05 readings 11 (Bayesian Updating with Discrete Priors), 12a and 12b (Probabilistic Prediction; Odds), 13a (Continuous Priors), 14a and 14b (Beta Distributions; Continuous Data), 15a and 15b (Conjugate Priors; Choosing Priors), 16 (Probability Intervals) and 20 (Comparison of Frequentist and Bayesian Inference). See [sources](../docs/sources.md).

**After this unit you can:** update a prior with data using a Bayes table, use the beta–binomial conjugate pair, make posterior predictions, and say when a Bayesian answer differs from a frequentist one.

## 1. Bayes' rule for parameters

[Unit 2](02-conditional-probability-and-bayes.md) applied Bayes' rule to events. Here the hypothesis is a parameter value $\theta$:

$$\underbrace{f(\theta \mid \text{data})}_{\text{posterior}} \;\propto\; \underbrace{L(\text{data} \mid \theta)}_{\text{likelihood (unit 6)}} \times \underbrace{f(\theta)}_{\text{prior}}$$

The $\propto$ means: multiply, then **normalize** so the result sums (or integrates) to 1.

## 2. The Bayes table

With a few discrete hypotheses, make a table:

| Hypothesis | Prior | Likelihood of one heads | Prior × likelihood | Posterior |
|---|---|---|---|---|
| fair coin, $p = 0.5$ | 1/3 | 0.5 | 1/6 | 1/3 |
| biased, $p = 0.75$ | 1/3 | 0.75 | 1/4 | 1/2 |
| biased, $p = 0.25$ | 1/3 | 0.25 | 1/12 | 1/6 |
| **Total** | 1 | | 1/2 | 1 |

The posterior column is the product column divided by its total (1/2). To update again with a new flip, use this posterior as the next prior.

## 3. Continuous priors and conjugacy

For a probability $p$, a convenient prior is the **beta distribution**, $f(p) \propto p^{a-1}(1-p)^{b-1}$, with mean $a/(a+b)$. Beta(1, 1) is uniform.

**Beta–binomial update:** with a Beta($a, b$) prior and $k$ successes in $n$ trials, the posterior is

$$\text{Beta}(a + k,\; b + n - k)$$

The prior acts like $a - 1$ earlier successes and $b - 1$ earlier failures. When the posterior stays in the same family as the prior, the prior is called **conjugate**. The normal prior with normal data is another conjugate pair.

![Beta(2,2) prior, then Beta(9,5) after 7 of 10 successes, then Beta(72,32) after 70 of 100: the posterior narrows around 0.7](images/beta-update.svg)

## 4. Predictions and intervals

- **Posterior predictive:** the probability that the next trial succeeds is the posterior mean, $(a + k)/(a + b + n)$. With a uniform prior this is Laplace's rule, $(k + 1)/(n + 2)$. It never predicts exactly 0 or 1 from finite data.
- **Probability (credible) interval:** a range holding 95% of the posterior. Unlike a confidence interval, it does mean "a 95% probability that $\theta$ is in here", given the prior.
- **Odds form:** posterior odds = prior odds × likelihood ratio (the **Bayes factor**). This is handy for chaining evidence.

## 5. Bayesian and frequentist inference

| | Frequentist ([unit 7](07-hypothesis-tests-and-confidence-intervals.md)) | Bayesian |
|---|---|---|
| Parameter | fixed, unknown | has a probability distribution |
| Needs a prior | no | yes, and it has to be justified |
| Output | p-values, confidence intervals | posterior, credible intervals, predictions |
| Interval meaning | 95% of such intervals catch $\theta$ | 95% probability $\theta$ is in it |

With a lot of data, the posterior is dominated by the likelihood, so the two usually agree. With little data, the prior matters, for better (sensible regularization) or worse (bias).

## Where it shows up

- ML: naive Bayes, Bayesian optimization, priors as regularization (a normal prior on weights gives L2 regularization; MAP estimation), and Thompson sampling in bandits.
- Security: reputation scores that start from a prior (a new IP address isn't scored 0% or 100% bad from one event), and updating the threat level as evidence arrives.

## Must know

> - Posterior ∝ likelihood × prior; normalize at the end
> - Bayes table: multiply columns, divide by the total
> - Beta($a,b$) + $k$ of $n$ → Beta($a+k$, $b+n-k$); mean $a/(a+b)$
> - Predictive success probability = posterior mean; uniform prior gives $(k+1)/(n+2)$
> - A credible interval is a probability statement about θ; a confidence interval is a statement about the procedure

## Common traps

- Forgetting to normalize.
- Using the same data twice (once to choose the prior, then again to update).
- A prior that gives a value probability 0: no data can ever raise it.

## Self-check

1. Prior Beta(1, 1). An endpoint passes 9 of 10 health checks. Give the posterior and the predicted probability that the next check passes.
2. Prior odds of compromise are 1 : 99. A finding is 20 times more likely on a compromised host. What are the posterior odds, and the posterior probability?
3. Why does a Beta(50, 50) prior move less than a Beta(1, 1) prior after 10 trials?

<details><summary>Answers</summary>

1. Beta(10, 2). Predictive probability $10/12 \approx 0.83$.
2. Posterior odds are 20 : 99, so the probability is $20/119 \approx 0.17$.
3. It's worth about 98 earlier trials, so 10 new ones barely shift the mean.

</details>

## Practice

- **Exercise:** [08_bayesian_inference.py](../exercises/08_bayesian_inference.py)
- **Problems:** the 18.05 problem sets that go with readings 11–16 and 20
- **Cards:** [cards/08-bayesian-inference.yaml](../cards/08-bayesian-inference.yaml)

**Sources:** 18.05 readings 11, 12a, 12b, 13a, 14a, 14b, 15a, 15b, 16 and 20. The regularization link is in MML ch. 8 (When Models Meet Data).
