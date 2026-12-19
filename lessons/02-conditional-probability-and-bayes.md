# 2. Conditional probability and Bayes' rule

**Part 1, unit 2.** Follows 18.05 reading 3 (Conditional Probability, Independence and Bayes' Theorem). See [sources](../docs/sources.md).

**After this unit you can:** compute conditional probabilities, use the law of total probability, turn $P(B \mid A)$ around into $P(A \mid B)$ with Bayes' rule, and explain why most alerts from an accurate detector can still be false alarms.

## 1. Conditional probability

$P(A \mid B)$ is the probability of A **given that B happened**. Knowing B shrinks the sample space to B:

$$P(A \mid B) = \frac{P(A \cap B)}{P(B)}$$

Rearranged, this is the **multiplication rule**: $P(A \cap B) = P(A \mid B)\,P(B)$.

Independence in this language: A and B are independent when $P(A \mid B) = P(A)$, which means knowing B tells you nothing about A.

## 2. Law of total probability

If $B_1, \dots, B_n$ split the sample space into disjoint pieces (attack or normal, say), then

$$P(A) = \sum_i P(A \mid B_i)\,P(B_i)$$

The probability of an alert is the weighted mix of how often each kind of traffic triggers one.

## 3. Bayes' rule

$$P(H \mid E) = \frac{P(E \mid H)\,P(H)}{P(E)}$$

Read it as: **posterior = likelihood × prior ÷ evidence.**

- $P(H)$, the **prior**: how likely the hypothesis was before the evidence.
- $P(E \mid H)$, the **likelihood**: how likely this evidence is if the hypothesis is true.
- $P(E)$: the overall chance of the evidence, from the law of total probability.
- $P(H \mid E)$, the **posterior**: the updated belief.

## 4. The base-rate fallacy

An intrusion detector catches 99% of attacks (its **sensitivity**) and fires on 1% of normal connections (its **false-positive rate**). Attacks are 0.1% of traffic. An alert fires. How likely is it to be an attack?

The fastest method is to count **natural frequencies** in an imagined 10,000 connections:

![Frequency tree: 10,000 connections; 10 attacks give about 10 true alerts; 9,990 normal give about 100 false alerts; so about 9% of alerts are attacks](images/bayes-alert-tree.svg)

$$P(\text{attack} \mid \text{alert}) = \frac{0.99 \times 0.001}{0.99 \times 0.001 + 0.01 \times 0.999} \approx 0.09$$

About 91% of alerts are false alarms, even though the detector is "99% accurate". When the base rate is low, false positives from the huge normal class swamp the true positives. Ways to fix it:

- **Lower the false-positive rate.** At a 0.1% false-positive rate the posterior rises to about 50%.
- **Raise the prior** by only scoring traffic that is already suspicious.
- **Combine independent evidence.** The posterior after one alert becomes the prior for the next. Two independent detectors that both fire give about 91%.

## Where it shows up

- Security: alert triage, spam filtering, the precision of any detector on rare events.
- ML: precision versus recall, class imbalance, naive Bayes classifiers, and Bayesian inference ([unit 8](08-bayesian-inference.md)).

## Must know

> - $P(A \mid B) = P(A \cap B) / P(B)$
> - Total probability: $P(A) = \sum_i P(A \mid B_i)P(B_i)$
> - Bayes: $P(H \mid E) = P(E \mid H)P(H) / P(E)$, posterior = likelihood × prior ÷ evidence
> - Rare event plus small false-positive rate means most positives are false. Use a frequency tree to check.
> - Sequential evidence: yesterday's posterior is today's prior

## Common traps

- Confusing $P(E \mid H)$ with $P(H \mid E)$ (the prosecutor's fallacy).
- Forgetting the false positives in the denominator.
- Combining two detectors as if they were independent when they look at the same feature.

## Self-check

1. 2% of emails are phishing. A filter flags 95% of phishing emails and 3% of legitimate ones. What share of flagged emails are phishing?
2. $P(A) = 0.3$, $P(B \mid A) = 0.5$, $P(B \mid A^c) = 0.2$. Find $P(B)$ and $P(A \mid B)$.
3. Which change helps the question 1 filter more: catching 99% of phishing, or flagging only 1% of legitimate mail?

<details><summary>Answers</summary>

1. $0.95 \times 0.02 / (0.95 \times 0.02 + 0.03 \times 0.98) = 0.019 / 0.0484 \approx 0.39$.
2. $P(B) = 0.5 \times 0.3 + 0.2 \times 0.7 = 0.29$. $P(A \mid B) = 0.15 / 0.29 \approx 0.52$.
3. Flagging 1% of legitimate mail: the posterior becomes $0.019 / (0.019 + 0.0098) \approx 0.66$. Catching 99% only reaches $0.0198 / (0.0198 + 0.0294) \approx 0.40$.

</details>

## Practice

- **Exercise:** [02_conditional_probability_and_bayes.py](../exercises/02_conditional_probability_and_bayes.py)
- **Problems:** the 18.05 problem set that goes with reading 3
- **Cards:** [cards/02-conditional-probability-and-bayes.yaml](../cards/02-conditional-probability-and-bayes.yaml)

**Sources:** 18.05 reading 3. The detector numbers are an illustration, not measured rates.
