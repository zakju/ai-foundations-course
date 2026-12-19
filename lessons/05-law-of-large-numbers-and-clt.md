# 5. The law of large numbers and the central limit theorem

**Part 1, unit 5.** Follows 18.05 reading 6b (Central Limit Theorem and the Law of Large Numbers). See [sources](../docs/sources.md).

**After this unit you can:** explain why averages settle down, compute the standard error of a mean, and use the central limit theorem to approximate probabilities about sums and averages.

## 1. The sample mean

Take $n$ independent draws $X_1, \dots, X_n$ from the same distribution, with mean $\mu$ and standard deviation $\sigma$ (**i.i.d.**: independent and identically distributed). Their average is

$$\bar{X}_n = \frac{X_1 + \cdots + X_n}{n}, \qquad E[\bar{X}_n] = \mu, \qquad \operatorname{Var}(\bar{X}_n) = \frac{\sigma^2}{n}$$

Both facts come straight from [unit 3](03-random-variables.md): linearity, and variances adding for independent draws, with the $1/n$ squared.

The **standard error** $\sigma/\sqrt{n}$ is the standard deviation of the average. To halve it you need **four times** the data.

## 2. Law of large numbers

As $n$ grows, $\bar{X}_n$ gets arbitrarily close to $\mu$ with high probability. This is why simulation works (unit 1's birthday estimate), why averages over long windows are stable baselines, and why training loss on a big dataset approximates the true expected loss.

## 3. Central limit theorem

For large $n$, the average is approximately normal, **whatever the shape of the original distribution**:

$$\bar{X}_n \approx N\!\left(\mu, \frac{\sigma^2}{n}\right) \qquad\text{equivalently}\qquad \frac{\bar{X}_n - \mu}{\sigma/\sqrt{n}} \approx N(0, 1)$$

The same holds for sums: $S_n = X_1 + \cdots + X_n \approx N(n\mu,\, n\sigma^2)$.

![Histograms of means of exponential data for n = 1, 2, 10 and 30; the skewed shape becomes a bell matching the red normal curve](images/clt.svg)

How large is "large"? About 30 is a common rule of thumb for moderately skewed data. Very skewed data needs more, and symmetric data needs fewer.

**Example.** Login times have mean 2.0 s and standard deviation 1.5 s (not normal). What is the chance that the average of 100 logins exceeds 2.3 s?

$$z = \frac{2.3 - 2.0}{1.5/\sqrt{100}} = 2, \qquad P(\bar{X} > 2.3) \approx 1 - \Phi(2) \approx 0.023$$

So an average that high in a 100-login window would be unusual, and worth a look.

## Where it shows up

- ML: mini-batch gradients are averages, so their noise shrinks like $1/\sqrt{\text{batch size}}$. Error bars on test accuracy use the standard error.
- Security: baselines and thresholds on averaged metrics ("alert if the 5-minute mean is 3 standard errors above normal").
- Everything in [unit 7](07-hypothesis-tests-and-confidence-intervals.md) rests on the CLT.

## Must know

> - $E[\bar{X}] = \mu$, $\operatorname{SD}(\bar{X}) = \sigma/\sqrt{n}$ (standard error)
> - 4× the data → half the standard error
> - LLN: $\bar{X}_n \to \mu$
> - CLT: $\bar{X}_n \approx N(\mu, \sigma^2/n)$ for large $n$, whatever the original shape; sums $\approx N(n\mu, n\sigma^2)$

## Common traps

- Using $\sigma$ instead of $\sigma/\sqrt{n}$ when the question is about an average.
- Thinking the CLT makes the *data* normal. Only the average (or sum) becomes normal.
- Applying it to dependent data, such as consecutive readings from a slowly drifting system.

## Self-check

1. A metric has standard deviation 12. What is the standard error of the mean of 36 readings?
2. How many readings does it take to make that standard error 1?
3. Each of 100 independent requests takes 50 ms on average with standard deviation 10 ms. About how likely is a total over 5.2 seconds?

<details><summary>Answers</summary>

1. $12/6 = 2$.
2. $12/\sqrt{n} = 1$ gives $n = 144$.
3. The total has mean 5,000 ms and standard deviation $10\sqrt{100} = 100$ ms. 5,200 is $2\sigma$ above, so about 0.023.

</details>

## Practice

- **Exercise:** [05_law_of_large_numbers_and_clt.py](../exercises/05_law_of_large_numbers_and_clt.py)
- **Problems:** the 18.05 problem set that goes with reading 6b
- **Cards:** [cards/05-law-of-large-numbers-and-clt.yaml](../cards/05-law-of-large-numbers-and-clt.yaml)

**Sources:** 18.05 reading 6b. The rule of thumb of 30 is a common convention, not a theorem.
