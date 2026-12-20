# 2. Conditional probability and Bayes' rule

**Part 1, unit 2.** Follows 18.05 reading 3 (Conditional Probability, Independence and Bayes' Theorem). See [sources](../docs/sources.md).

**After this unit you can:** update a probability when new information arrives, use the law of total probability, turn $P(B \mid A)$ around into $P(A \mid B)$ with Bayes' rule, and explain why most alerts from an accurate detector can still be false alarms.

## The question

An intrusion detector catches 99% of attacks and raises a false alarm on only 1% of normal connections. It fires. How likely is it that this is a real attack?

Most people answer "about 99%". The real answer, for typical traffic, is closer to **9%**. This unit shows why, and the reasoning behind it (Bayes' rule) is one of the most useful ideas in both security and machine learning.

## 1. Conditional probability: probability after you learn something

Probabilities change when you learn things. The chance a random person is over 1.9 m tall is small. The chance **given that** they play professional basketball is large. Same question, new information, different answer.

$P(A \mid B)$ is read "the probability of A **given** B": how likely A is once you know B happened.

**The key idea: knowing B shrinks the world to B.** Every outcome outside B is now ruled out. Among what's left, the only way for A to happen is in the overlap $A \cap B$. So the new probability of A is the share of B that is also A:

$$P(A \mid B) = \frac{P(A \cap B)}{P(B)}$$

![Left: A takes up a third of the whole space. Right: once B is known, only B remains, and A∩B takes up 0.4 of it, so P(A | B) = 0.4](images/conditional-area.svg)

In the picture, A covers a third of the whole space, so $P(A) \approx 0.33$. But A covers 40% of B, so once you know B happened, $P(A \mid B) = 0.4$. The information made A more likely.

**Worked example.** In a log of 1,000 logins, 200 came from abroad, and 30 of those failed. What's the chance a login failed, given it came from abroad?

- B = "from abroad": 200 logins. A ∩ B = "from abroad and failed": 30.
- $P(\text{failed} \mid \text{abroad}) = 30/200 = 0.15$.

You divide by 200 (the logins that are still possible once you know "abroad"), not by 1,000.

### The multiplication rule

Rearranging the definition gives a way to find the chance of **both**:

$$P(A \cap B) = P(A \mid B)\,P(B)$$

In words: for both to happen, B must happen, and then A must happen given B. **Example:** 20% of logins come from abroad, and 15% of those fail, so 3% of all logins are failed foreign logins ($0.15 \times 0.20$).

### Independence, again

[Unit 1](01-counting-and-probability.md) said independent means "knowing one doesn't change the other". Now that can be written exactly: A and B are independent when

$$P(A \mid B) = P(A)$$

Plug that into the multiplication rule and you get unit 1's $P(A \cap B) = P(A)P(B)$.

## 2. The law of total probability: adding up the cases

Sometimes the direct chance of something is unknown, but its chance **in each case** is known. Then split into cases, and add up.

**Example.** What fraction of all connections cause an alert?

- Attacks are 0.1% of connections, and 99% of them trigger an alert.
- Normal traffic is 99.9%, and 1% of it triggers an alert.

Each case contributes (its share) × (its alert rate):

$$P(\text{alert}) = 0.99 \times 0.001 + 0.01 \times 0.999 = 0.00099 + 0.00999 = 0.01098$$

About 1.1% of connections alert. In general, if $B_1, \dots, B_n$ are cases that don't overlap and cover everything:

$$P(A) = \sum_i P(A \mid B_i)\,P(B_i)$$

Think of it as a **weighted average** of the alert rates, weighted by how common each case is.

## 3. Bayes' rule: turning the question around

The detector's spec sheet tells you $P(\text{alert} \mid \text{attack})$: how often it fires on attacks. What an analyst wants is the reverse, $P(\text{attack} \mid \text{alert})$: given that it fired, is it real? These two are **not the same**, and confusing them is one of the most common reasoning errors there is.

Bayes' rule turns one into the other. It comes straight from writing $P(A \cap B)$ two ways with the multiplication rule:

$$P(H \mid E)\,P(E) = P(H \cap E) = P(E \mid H)\,P(H)$$

Divide by $P(E)$:

$$P(H \mid E) = \frac{P(E \mid H)\,P(H)}{P(E)}$$

Here H is a **hypothesis** (an attack is happening) and E is the **evidence** (an alert). The parts have names:

| Part | Name | Meaning |
|---|---|---|
| $P(H)$ | **prior** | how likely the hypothesis was before the evidence |
| $P(E \mid H)$ | **likelihood** | how likely this evidence is if the hypothesis is true |
| $P(E)$ | **evidence** | how likely the evidence is overall (from the law of total probability) |
| $P(H \mid E)$ | **posterior** | the updated belief after seeing the evidence |

**In one line: posterior = likelihood × prior ÷ evidence.**

## 4. The base-rate fallacy, worked through

Now answer the question. The fastest reliable method is to stop thinking in percentages and count **imaginary people** (or connections). This is called using **natural frequencies**.

Imagine 10,000 connections:

1. **Split by the prior.** 0.1% are attacks: **10 attacks** and **9,990 normal**.
2. **Apply the detector to each group.** It catches 99% of the 10 attacks: about **10 true alerts**. It fires on 1% of the 9,990 normal: about **100 false alerts**.
3. **Look only at the alerts.** There are about 110. Of those, 10 are attacks.

![Frequency tree: 10,000 connections; 10 attacks give about 10 true alerts; 9,990 normal give about 100 false alerts; so about 9% of alerts are attacks](images/bayes-alert-tree.svg)

$$P(\text{attack} \mid \text{alert}) \approx \frac{10}{10 + 100} \approx 9\%$$

The same with Bayes' rule, using the law of total probability for the bottom:

$$P(\text{attack} \mid \text{alert}) = \frac{0.99 \times 0.001}{0.01098} \approx 0.09$$

**Why it happens:** the detector is good, but attacks are rare. A 1% error rate applied to a **huge** group (normal traffic) produces more alerts than a 99% hit rate applied to a **tiny** group (attacks). Ignoring how rare the thing is, the **base rate**, is the **base-rate fallacy**.

### How to fix it

The tree shows where to push:

- **Lower the false-positive rate.** At 0.1% false alarms, the false-alert branch drops from about 100 to about 10, and the posterior rises to about 50%.
- **Raise the prior.** Only run the detector on traffic that's already suspicious (say, from flagged IP addresses). If 10% of that traffic is attacks, the same detector's posterior is over 90%.
- **Combine evidence.** If a second, independent detector also fires, the first posterior (9%) becomes the new prior. Running Bayes' rule again gives about 91%.

That last point is general: **yesterday's posterior is today's prior.** Bayes' rule is a way to keep updating as evidence arrives.

## Try it

Simulate the detector and count:

```python
import random
alerts = attacks = 0
for _ in range(1_000_000):
    attack = random.random() < 0.001
    alert = random.random() < (0.99 if attack else 0.01)
    if alert:
        alerts += 1
        attacks += attack
print(attacks / alerts)   # about 0.09
```

Then change 0.01 to 0.001 and watch the answer jump.

## Back to the question

The detector's 99% describes $P(\text{alert} \mid \text{attack})$. The question asked for $P(\text{attack} \mid \text{alert})$, which also depends on how rare attacks are. With attacks at 0.1% of traffic, the answer is about 9%. Accuracy alone tells you nothing about how much to trust an alert; the base rate matters just as much.

## Where it shows up

- **Security:** alert triage, spam and phishing filters, the precision of any detector looking for rare events, fraud scoring.
- **ML:** precision versus recall, class imbalance, naive Bayes classifiers, and Bayesian inference ([unit 8](08-bayesian-inference.md)).

## Must know

> - $P(A \mid B) = P(A \cap B) / P(B)$: knowing B shrinks the world to B
> - Total probability: $P(A) = \sum_i P(A \mid B_i)P(B_i)$, a weighted average over cases
> - Bayes: $P(H \mid E) = P(E \mid H)P(H) / P(E)$, posterior = likelihood × prior ÷ evidence
> - $P(E \mid H) \ne P(H \mid E)$
> - Rare event plus small false-positive rate means most positives are false. Use a frequency tree to check.
> - Sequential evidence: yesterday's posterior is today's prior

## Common traps

- Confusing $P(E \mid H)$ with $P(H \mid E)$ (the prosecutor's fallacy).
- Forgetting the false positives in the denominator.
- Dividing by the whole population instead of by the condition (1,000 instead of 200 in the login example).
- Combining two detectors as if they were independent when they look at the same feature.

## Self-check

1. 2% of emails are phishing. A filter flags 95% of phishing emails and 3% of legitimate ones. What share of flagged emails are phishing?
2. $P(A) = 0.3$, $P(B \mid A) = 0.5$, $P(B \mid A^c) = 0.2$. Find $P(B)$ and $P(A \mid B)$.
3. Which change helps the question 1 filter more: catching 99% of phishing, or flagging only 1% of legitimate mail?

<details><summary>Answers</summary>

1. Per 10,000 emails: 200 phishing, 190 flagged; 9,800 legitimate, 294 flagged. $190 / (190 + 294) \approx 0.39$.
2. $P(B) = 0.5 \times 0.3 + 0.2 \times 0.7 = 0.29$. $P(A \mid B) = 0.15 / 0.29 \approx 0.52$.
3. Flagging 1% of legitimate mail: false flags drop to 98, so $190 / 288 \approx 0.66$. Catching 99% only reaches $198 / 492 \approx 0.40$.

</details>

## Practice

- **Exercise:** [02_conditional_probability_and_bayes.py](../exercises/02_conditional_probability_and_bayes.py)
- **Problems:** the 18.05 problem set that goes with reading 3
- **Cards:** [anki/cards/02-conditional-probability-and-bayes.yaml](../anki/cards/02-conditional-probability-and-bayes.yaml)

**Sources:** 18.05 reading 3. The detector numbers are an illustration, not measured rates.
