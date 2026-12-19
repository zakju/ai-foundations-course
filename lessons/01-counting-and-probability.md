# 1. Counting and probability

**Part 1, unit 1.** Follows 18.05 readings 1b (Counting and Sets) and 2 (Probability: Terminology and Examples). See [sources](../docs/sources.md).

**After this unit you can:** count arrangements and selections, use the rules of probability (complement, union, independence), and work out how big a password keyspace is or how soon a collision becomes likely.

## 1. The vocabulary

- An **experiment** has outcomes that can't be predicted in advance, such as rolling a die or generating a session token.
- The **sample space** $\Omega$ is the set of all possible outcomes.
- An **event** is a subset of $\Omega$, such as "the roll is even" = {2, 4, 6}.
- A **probability function** gives each event a number between 0 and 1, with $P(\Omega) = 1$.

When every outcome is equally likely, probability comes down to counting:

$$P(A) = \frac{|A|}{|\Omega|}$$

## 2. Counting

| Situation | Formula | Example |
|---|---|---|
| Choose with order, repeats allowed (strings, PINs) | $n^k$ | 4-digit PINs: $10^4 = 10{,}000$ |
| Arrange all $n$ items in order | $n!$ | Orders of 5 tasks: $5! = 120$ |
| Choose $k$ of $n$ **in order**, no repeats (permutations) | $\dfrac{n!}{(n-k)!}$ | Gold, silver and bronze among 8 runners: $8 \cdot 7 \cdot 6 = 336$ |
| Choose $k$ of $n$, **order ignored**, no repeats (combinations) | $\dbinom{n}{k} = \dfrac{n!}{k!\,(n-k)!}$ | 5-card hands: $\binom{52}{5} = 2{,}598{,}960$ |

**How to tell them apart:** ask "does swapping two chosen items give a different result?" If it does, order matters (permutation). If it doesn't, use a combination.

The **multiplication rule** underlies all of them: if one step can go $a$ ways and the next $b$ ways, the two together can go $a \cdot b$ ways.

## 3. The rules of probability

- **Complement:** $P(A^c) = 1 - P(A)$. Use it whenever "at least one" appears, because "none" is usually easier to count.
- **Union (inclusion–exclusion):** $P(A \cup B) = P(A) + P(B) - P(A \cap B)$.

![Two overlapping circles A and B: adding P(A) and P(B) counts the overlap twice](images/inclusion-exclusion.svg)

- **Disjoint** events can't both happen ($A \cap B = \emptyset$), so their probabilities just add.
- **Independent** events don't affect each other: $P(A \cap B) = P(A)\,P(B)$. Disjoint is not the same as independent. Two disjoint events with nonzero probability are always dependent, because knowing one happened tells you the other did not.

## 4. Worked examples

**Keyspace.** A password of 8 lowercase letters has $26^8 \approx 2.1 \times 10^{11}$ possibilities. Adding uppercase letters and digits makes it $62^8 \approx 2.2 \times 10^{14}$, about 1,000 times more. Adding two more characters instead gives $26^{10} \approx 1.4 \times 10^{14}$. Length grows the keyspace exponentially, while a bigger alphabet only grows the base.

**Birthday problem (collisions).** What is the chance that at least two of $n$ people share a birthday? Use the complement:

$$P(\text{no match}) = \frac{365}{365} \cdot \frac{364}{365} \cdots \frac{365-n+1}{365}$$

At $n = 23$ the chance of a match is already about 0.507. The same math says a hash with $b$ output bits is expected to have a collision after about $2^{b/2}$ inputs, not $2^b$. This is the **birthday bound**, and it's why collision resistance needs twice as many bits as you might expect.

## Where it shows up

- Security: brute-force cost, token and nonce sizes, hash collisions.
- ML: counting feature combinations and possible models, and the probability rules every later unit builds on.

## Must know

> - $P(A) = |A| / |\Omega|$ when outcomes are equally likely
> - $n^k$ (with repeats), $n!/(n-k)!$ (in order), $\binom{n}{k}$ (order ignored)
> - "At least one" → use the complement
> - $P(A \cup B) = P(A) + P(B) - P(A \cap B)$
> - Independent: $P(A \cap B) = P(A)P(B)$. Disjoint is not the same as independent.
> - Birthday bound: collisions become likely after about $\sqrt{N}$ draws from $N$ values

## Common traps

- Using a combination when order matters, or the reverse.
- Adding probabilities of events that aren't disjoint.
- Calling disjoint events independent.

## Self-check

1. How many 6-character tokens can be made from the 16 hex digits?
2. A committee of 3 is picked from 10 people. How many committees are possible? How many if the 3 get different roles?
3. Two fair dice are rolled. What is the chance of at least one six?
4. $P(A) = 0.5$, $P(B) = 0.4$ and $P(A \cup B) = 0.7$. Are A and B independent?

<details><summary>Answers</summary>

1. $16^6 = 16{,}777{,}216$.
2. $\binom{10}{3} = 120$. With roles: $10 \cdot 9 \cdot 8 = 720$.
3. $1 - (5/6)^2 = 11/36 \approx 0.306$.
4. $P(A \cap B) = 0.5 + 0.4 - 0.7 = 0.2 = 0.5 \times 0.4$. Yes, they are independent.

</details>

## Practice

- **Exercise:** [01_counting_and_probability.py](../exercises/01_counting_and_probability.py)
- **Problems:** the 18.05 problem set that goes with readings 1b and 2
- **Cards:** [cards/01-counting-and-probability.yaml](../cards/01-counting-and-probability.yaml)

**Sources:** 18.05 readings 1b and 2. The keyspace and birthday-bound applications are standard results, worked here.
