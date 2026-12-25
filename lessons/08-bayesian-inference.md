# 8. Bayesian inference

**Part 1, unit 8.** Follows 18.05 readings 11 (Bayesian Updating with Discrete Priors), 12a and 12b (Probabilistic Prediction; Odds), 13a (Continuous Priors), 14a and 14b (Beta Distributions; Continuous Data), 15a and 15b (Conjugate Priors; Choosing Priors), 16 (Probability Intervals) and 20 (Comparison of Frequentist and Bayesian Inference). See [sources](../docs/sources.md).

**After this unit you can:** treat an unknown parameter as something you hold beliefs about, update those beliefs with data using a Bayes table or the beta–binomial shortcut, make predictions that account for your uncertainty, and say when this approach gives different answers from [unit 7](07-hypothesis-tests-and-confidence-intervals.md)'s.

## The question

A new IP address has made 3 requests, and all 3 were malicious. What's the probability its **next** request is malicious?

Maximum likelihood ([unit 6](06-maximum-likelihood.md)) says $3/3 = 100\%$. That seems too confident after only three requests; one benign request would prove it wrong. And an IP address with 300 out of 300 malicious requests surely deserves a more confident answer than one with 3 out of 3. Bayesian inference handles both cases sensibly.

## 1. The shift in viewpoint

In [unit 2](02-conditional-probability-and-bayes.md), Bayes' rule updated the probability of an **event** (is this an attack?). Here the same rule updates beliefs about a **parameter**: an unknown number such as an IP address's true malicious rate $p$.

Instead of a single best guess, you hold a whole **distribution** of beliefs over possible values of $p$: some values more plausible, some less. Data reshapes that distribution:

$$\underbrace{f(\theta \mid \text{data})}_{\text{posterior: belief after}} \;\propto\; \underbrace{L(\text{data} \mid \theta)}_{\text{likelihood: unit 6}} \times \underbrace{f(\theta)}_{\text{prior: belief before}}$$

The $\propto$ ("proportional to") means: multiply prior by likelihood, then rescale so everything adds to 1 (**normalize**). The bottom of Bayes' rule, $P(\text{data})$, is just that rescaling constant, so you never need to compute it separately.

## 2. The Bayes table: doing it by hand

With a few possible values, a table does everything.

**Example.** A batch of emails came through one of three mail servers, but the log doesn't say which. On the clean server 20% of emails are phishing, on the mixed one 50%, on the hijacked one 80%. All three are equally likely. The first email you open is phishing. Which server is it likely to be?

| Hypothesis | Prior | Likelihood of phishing | Prior × likelihood | Posterior |
|---|---|---|---|---|
| clean, $p = 0.2$ | 1/3 | 0.2 | 1/15 | 2/15 |
| mixed, $p = 0.5$ | 1/3 | 0.5 | 1/6 | 1/3 |
| hijacked, $p = 0.8$ | 1/3 | 0.8 | 4/15 | 8/15 |
| **Total** | 1 | | 1/2 | 1 |

**Step by step:**

1. **Prior column:** before opening anything, each server is equally likely.
2. **Likelihood column:** how likely is a phishing email under each hypothesis?
3. **Multiply** across each row.
4. **Normalize:** add up the product column (1/2) and divide each entry by it.

The hijacked server became the favorite, and the clean one lost ground. Nothing was ruled out; one email is weak evidence.

**To update again,** the posterior becomes the new prior. Open another email, find phishing again, and the hijacked server climbs further. That's learning from data, one step at a time.

## 3. Continuous parameters: the beta distribution

For a rate $p$ that could be anything from 0 to 1, you need a prior over that whole range. The standard choice is the **beta distribution**:

$$f(p) \propto p^{a-1}(1-p)^{b-1}, \qquad\text{mean } \frac{a}{a+b}$$

**How to think about $a$ and $b$:** Beta($a$, $b$) is the belief you'd have after seeing about $a - 1$ successes and $b - 1$ failures, starting from no opinion. So:

- **Beta(1, 1)** is flat: every value of $p$ equally plausible (no prior data).
- **Beta(2, 2)** gently favors the middle (like having seen 1 success and 1 failure).
- **Beta(50, 50)** is firmly centered on 0.5 (like 49 of each). It will take a lot of data to move.

### The beta–binomial update

Here's why the beta is so convenient. Start with Beta($a$, $b$), then see $k$ successes in $n$ trials. Multiply prior by likelihood:

$$p^{a-1}(1-p)^{b-1} \times p^k(1-p)^{n-k} = p^{(a+k)-1}(1-p)^{(b+n-k)-1}$$

That's another beta distribution. So the update is just **adding counts**:

$$\text{Beta}(a, b) \;\xrightarrow{\;k \text{ of } n\;}\; \text{Beta}(a + k,\; b + n - k)$$

When the posterior stays in the same family as the prior like this, the prior is called **conjugate**. (The normal prior with normal data is another conjugate pair.)

![Beta(2,2) prior compared with separate posteriors from 7 of 10 and 70 of 100 successes, each updated directly from that same prior](images/beta-update.svg)

The picture compares **two separate updates from the same Beta(2,2) prior**, not consecutive batches: 7 successes in 10 trials give Beta(9,5), while 70 in 100 give Beta(72,32). The larger sample produces a narrower posterior around 0.7. If instead the 70 of 100 were *additional* observations after the first 10, the sequential posterior would be Beta(79,35). **More data, more certainty**, which is exactly what maximum likelihood alone couldn't express.

## 4. Predictions and intervals

**Predicting the next outcome.** The probability the next trial succeeds, averaging over everything you believe about $p$, is the posterior mean:

$$P(\text{next is a success}) = \frac{a + k}{a + b + n}$$

With a flat prior, Beta(1, 1), this is **Laplace's rule of succession**: $(k + 1)/(n + 2)$. It never predicts exactly 0 or 1 from finite data, which is wise.

**Credible intervals.** A 95% **credible interval** (or probability interval) is a range holding 95% of the posterior. Unlike [unit 7](07-hypothesis-tests-and-confidence-intervals.md)'s confidence interval, it **does** mean "95% probability the parameter is in here", given the prior.

**The odds form.** Bayes' rule is neat in odds: **posterior odds = prior odds × likelihood ratio**. The likelihood ratio (or **Bayes factor**) measures how much more likely the evidence is under one hypothesis than the other. Example: prior odds of compromise 1 : 99, and a finding 20 times more likely on a compromised host, give posterior odds 20 : 99, a probability of about 17%.

## 5. Bayesian and frequentist inference

| | Frequentist ([unit 7](07-hypothesis-tests-and-confidence-intervals.md)) | Bayesian |
|---|---|---|
| Parameter | a fixed, unknown number | something you hold a probability distribution over |
| Needs a prior | no | yes, and it has to be justified |
| Output | p-values, confidence intervals | posterior, credible intervals, predictions |
| Interval meaning | 95% of such intervals catch $\theta$ | 95% probability $\theta$ is in it |

**When do they disagree?** With lots of data, the likelihood dominates and both give nearly the same answers. With little data, the prior matters, for better (it prevents silly overconfidence, as in the question) or worse (a bad prior biases the result). The honest practice is to say what prior was used and check whether a reasonable alternative changes the conclusion.

## Try it

Compute the posterior on a grid, with no formula, and compare it to the beta shortcut:

```python
import numpy as np
p = np.linspace(0.001, 0.999, 999)
prior = np.ones_like(p)                    # Beta(1, 1): flat
posterior = prior * p**3 * (1 - p)**0      # 3 of 3 malicious
posterior /= posterior.sum()
print((p * posterior).sum())               # about 0.8 = (3+1)/(3+2)
```

## Back to the question

With a flat prior, 3 malicious out of 3 gives Beta(4, 1), and the chance the next request is malicious is $4/5 = 80\%$: suspicious, but not certain. With 300 out of 300 it would be $301/302 \approx 99.7\%$. The Bayesian answer grows more confident as evidence accumulates, exactly as it should. And if you know most new IP addresses are benign, a prior like Beta(1, 9) encodes that, and the answer after 3 of 3 becomes $4/13 \approx 31\%$.

## Where it shows up

- **ML:** naive Bayes classifiers, Bayesian optimization of hyperparameters, Thompson sampling in bandits, and regularization (a normal prior on a model's weights is exactly L2 regularization).
- **Security:** reputation scores that start from a prior, so a new IP address isn't scored 0% or 100% bad from one event, and threat levels updated as evidence arrives.

## Must know

> - Posterior ∝ likelihood × prior; normalize at the end
> - Bayes table: multiply across rows, divide by the column total
> - Beta($a,b$) ≈ having seen $a-1$ successes and $b-1$ failures; mean $a/(a+b)$
> - Beta($a,b$) + $k$ of $n$ → Beta($a+k$, $b+n-k$)
> - Predictive success probability = posterior mean; flat prior gives $(k+1)/(n+2)$
> - Posterior odds = prior odds × likelihood ratio
> - A credible interval is a probability statement about θ; a confidence interval is a statement about the procedure

## Common traps

- Forgetting to normalize.
- Using the same data twice (once to choose the prior, then again to update).
- Treating separate updates from a common prior as sequential updates.
- A prior that gives a possible value probability 0: no data can ever raise it.

## Self-check

1. Prior Beta(1, 1). An endpoint passes 9 of 10 health checks. Give the posterior and the predicted probability that the next check passes.
2. In the mail server table, a second email is also phishing. What is the posterior probability of the hijacked server now?
3. Why does a Beta(50, 50) prior move less than a Beta(1, 1) prior after 10 trials?

<details><summary>Answers</summary>

1. Beta(10, 2). Predictive probability $10/12 \approx 0.83$.
2. New prior (2/15, 1/3, 8/15) times likelihood (0.2, 0.5, 0.8) gives (2/75, 1/6, 32/75), total 31/50. The hijacked server: $(32/75)/(31/50) = 64/93 \approx 0.69$.
3. It's worth about 98 earlier trials, so 10 new ones barely shift the mean.

</details>

## Practice

- **Exercise:** [08_bayesian_inference.py](../exercises/08_bayesian_inference.py)
- **Problems:** the 18.05 problem sets that go with readings 11–16 and 20
- **Cards:** [anki/cards/08-bayesian-inference.yaml](../anki/cards/08-bayesian-inference.yaml)

**Sources:** 18.05 readings 11, 12a, 12b, 13a, 14a, 14b, 15a, 15b, 16 and 20. The regularization link is in MML ch. 8 (When Models Meet Data).
