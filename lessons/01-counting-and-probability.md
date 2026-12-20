# 1. Counting and probability

**Part 1, unit 1.** Follows 18.05 readings 1b (Counting and Sets) and 2 (Probability: Terminology and Examples). See [sources](../docs/sources.md).

**After this unit you can:** count arrangements and selections without listing them, use the rules of probability (complement, union, independence), and work out how big a password keyspace is or how soon two random values are likely to collide.

## The question

A web app gives each session a random 32-bit ID. With 100,000 sessions active at once, how likely is it that two of them got the **same** ID? Most people guess "almost impossible", since there are over 4 billion possible IDs. By the end of this unit you can compute the answer, and it is not small.

## 1. What a probability is

Start with a die. Before it's rolled, six results are possible and none is favored. Saying "the chance of a 3 is 1/6" means: if you could repeat the roll many times, about one roll in six would be a 3. Probability is a way to put a number on uncertainty, from 0 (can't happen) to 1 (certain).

To talk about this precisely, a few words help:

- An **experiment** is anything whose result isn't known in advance: rolling a die, generating a session ID, picking a random packet to inspect.
- The **sample space** $\Omega$ (omega) is the list of every possible result. For one die, $\Omega = \{1, 2, 3, 4, 5, 6\}$.
- An **event** is any collection of results you care about, written as a subset of $\Omega$. "The roll is even" is the event $\{2, 4, 6\}$.
- A **probability function** gives each event a number between 0 and 1, with the whole sample space getting $P(\Omega) = 1$ (something must happen).

**When every result is equally likely,** probability is just counting:

$$P(A) = \frac{\text{number of results in } A}{\text{number of results in } \Omega} = \frac{|A|}{|\Omega|}$$

For "even": 3 good results out of 6, so $P = 3/6 = 1/2$.

This is why counting matters. Real problems have sample spaces far too big to list (every possible 12-character password), so you need ways to count them without writing them out.

## 2. Counting without listing

### The multiplication rule: the idea everything else comes from

If a choice happens in steps, and step 1 can go $a$ ways and step 2 can go $b$ ways (whatever happened in step 1), then the two steps together can go $a \times b$ ways.

**Why:** picture a tree. Step 1 has $a$ branches. Each of those splits into $b$ branches for step 2. Counting the tips of the tree gives $a \times b$.

**Example:** a lunch special has 3 mains and 4 drinks. There are $3 \times 4 = 12$ possible lunches.

Every counting formula below is this rule applied in a particular situation.

### Choices with repeats allowed: $n^k$

A PIN has 4 positions, each a digit from 0–9. Each position is a step with 10 options, and repeats are fine, so:

$$10 \times 10 \times 10 \times 10 = 10^4 = 10{,}000$$

In general, $k$ positions each filled from $n$ symbols gives $n^k$ possibilities.

### Arranging items in order: $n!$

How many ways can 5 tasks be put in order? The first slot has 5 choices. Once one is used, the second slot has 4 left, then 3, 2, 1:

$$5 \times 4 \times 3 \times 2 \times 1 = 5! = 120$$

The notation $n!$ ("n factorial") means this product. By convention, $0! = 1$ (there's exactly one way to arrange nothing).

### Choosing some, in order (permutations): $\dfrac{n!}{(n-k)!}$

Eight runners compete for gold, silver and bronze. Gold can go to any of 8, silver to any of the remaining 7, bronze to any of the remaining 6:

$$8 \times 7 \times 6 = 336$$

That is the start of $8!$, stopping after 3 factors. A tidy way to write "the first $k$ factors of $n!$" is $n!/(n-k)!$, because dividing by $(n-k)!$ cancels the factors you didn't use: $\frac{8!}{5!} = \frac{8 \cdot 7 \cdot 6 \cdot 5!}{5!} = 336$.

### Choosing some, order ignored (combinations): $\dbinom{n}{k}$

Now pick a 3-person committee from 8 people, with no roles. The 336 ordered picks count each committee several times: the committee {Ana, Ben, Cy} appears as Ana-Ben-Cy, Ana-Cy-Ben, Ben-Ana-Cy and so on, which is $3! = 6$ orderings. So divide by them:

$$\binom{8}{3} = \frac{336}{3!} = \frac{336}{6} = 56$$

In general:

$$\binom{n}{k} = \frac{n!}{k!\,(n-k)!} \qquad\text{read "n choose k"}$$

The extra $k!$ in the bottom is exactly "divide out the orderings that don't matter".

### Which one to use

Ask one question: **does swapping two of the chosen items give a different result?**

- Yes (podium places, passwords, task order) → order matters → $n^k$ if repeats are allowed, otherwise $n!/(n-k)!$.
- No (committees, poker hands, a set of features) → order doesn't matter → $\binom{n}{k}$.

| Situation | Formula | Example |
|---|---|---|
| With order, repeats allowed | $n^k$ | 4-digit PINs: $10^4 = 10{,}000$ |
| Arrange all $n$ | $n!$ | Orders of 5 tasks: $120$ |
| Choose $k$ in order, no repeats | $n!/(n-k)!$ | Podium from 8 runners: $336$ |
| Choose $k$, order ignored | $\binom{n}{k}$ | 5-card hands: $\binom{52}{5} = 2{,}598{,}960$ |

## 3. The rules of probability

### The complement: count what didn't happen

The **complement** $A^c$ is "A did not happen". Since exactly one of them happens, their probabilities add to 1:

$$P(A^c) = 1 - P(A)$$

This is most useful for **"at least one"** questions, which are messy to count directly (exactly one, or exactly two, or ...) but easy through "none". For example, the chance of at least one six in 4 rolls: "no six" has probability $(5/6)^4 \approx 0.48$, so "at least one six" is $1 - 0.48 = 0.52$.

### Either one: inclusion–exclusion

"A or B" (written $A \cup B$, the **union**) happens if either one does. The tempting answer $P(A) + P(B)$ is wrong when they can happen together, because the overlap $A \cap B$ (the **intersection**, "both") gets counted twice. Subtract it once:

$$P(A \cup B) = P(A) + P(B) - P(A \cap B)$$

![Two overlapping circles A and B: adding P(A) and P(B) counts the overlap twice](images/inclusion-exclusion.svg)

**Example:** 30% of hosts run an outdated OS, 20% have an exposed admin port, and 10% have both. The share with at least one of these problems is $0.30 + 0.20 - 0.10 = 0.40$, not 0.50.

If the events can't happen together (they are **disjoint**, $A \cap B$ is empty), the overlap is zero and the probabilities simply add.

### Both: independence

Two events are **independent** if knowing one happened doesn't change the chance of the other. Two separate coin flips are independent; "it's raining" and "the ground is wet" are not. For independent events:

$$P(A \cap B) = P(A)\,P(B)$$

**Why multiply:** half of all flip pairs have heads first. Of those, half also have heads second. Half of a half is a quarter.

**Disjoint is not the same as independent.** If A and B are disjoint (and both possible), then knowing A happened tells you B definitely did not. That's the opposite of independence: they are strongly dependent.

## 4. Worked examples

### Example 1: password keyspace

How many 8-character passwords use only lowercase letters? Each position has 26 options and repeats are allowed, so $26^8 \approx 2.1 \times 10^{11}$.

Two ways to make it bigger:

- **Bigger alphabet:** add uppercase and digits (62 symbols): $62^8 \approx 2.2 \times 10^{14}$, about 1,000 times more.
- **Longer password:** keep lowercase, add 2 characters: $26^{10} \approx 1.4 \times 10^{14}$, about 680 times more.

Both help. The deeper point: length is the **exponent**, so every extra character multiplies the keyspace by the whole alphabet size again. That's why length guidance dominates password advice.

### Example 2: the birthday problem, step by step

What's the chance that at least two people in a group of $n$ share a birthday (ignoring leap years)?

1. "At least one shared pair" is hard to count directly, so use the **complement**: everyone has a **different** birthday.
2. Line people up. Person 1 can have any day: $365/365$. Person 2 must avoid one day: $364/365$. Person 3 must avoid two: $363/365$. And so on.
3. These are steps in a row, so multiply:
$$P(\text{all different}) = \frac{365}{365}\cdot\frac{364}{365}\cdot\frac{363}{365}\cdots\frac{365-n+1}{365}$$
4. Subtract from 1 to get "at least one match".

At $n = 23$ the chance of a match is about 0.507, better than even.

**Why so soon?** The question isn't "does someone share a particular person's birthday" (that would need about 253 people for even odds). It's "does **any pair** match". With 23 people there are $\binom{23}{2} = 253$ pairs, and each pair is a separate chance of a match.

## Try it

Check the birthday answer by simulation. Make random groups and see how often a repeat appears:

```python
import random
trials = 20_000
hits = sum(len(set(random.randrange(365) for _ in range(23))) < 23 for _ in range(trials))
print(hits / trials)   # about 0.51
```

`set` removes duplicates, so a set shorter than the group means at least two people matched. Change 23 to other sizes and watch the chance climb.

## Back to the question

Session IDs are birthdays with $N = 2^{32} \approx 4.3$ billion "days". The birthday reasoning gives a useful rule: **repeats become a real risk after about $\sqrt{N}$ draws** (the chance reaches 50% at about $1.18\sqrt{N}$). Here $\sqrt{2^{32}} = 2^{16} = 65{,}536$. With 100,000 sessions, well past that, a collision is **more likely than not** (the exact chance is about 69%).

This is the **birthday bound**, and it's why a $b$-bit hash or ID gives only about $b/2$ bits of collision resistance. Security-sensitive IDs use 128 bits or more, so that $\sqrt{N} = 2^{64}$ is out of reach.

## Where it shows up

- **Security:** brute-force cost, token and nonce sizes, hash collisions, the odds that a random guess hits a valid key.
- **ML:** counting possible feature combinations or models, and the probability rules every later unit builds on.

## Must know

> - $P(A) = |A| / |\Omega|$ when outcomes are equally likely
> - Multiplication rule: steps of $a$ and $b$ ways give $a \times b$
> - $n^k$ (with repeats), $n!/(n-k)!$ (in order), $\binom{n}{k}$ (order ignored); test by asking whether swapping changes the result
> - "At least one" → use the complement
> - $P(A \cup B) = P(A) + P(B) - P(A \cap B)$
> - Independent: $P(A \cap B) = P(A)P(B)$. Disjoint is not the same as independent.
> - Birthday bound: collisions become a real risk after about $\sqrt{N}$ draws from $N$ values (50% at about $1.18\sqrt{N}$)

## Common traps

- Using a combination when order matters, or the reverse.
- Adding probabilities of events that aren't disjoint.
- Calling disjoint events independent.
- Counting "at least one" directly instead of through the complement.

## Self-check

1. How many 6-character tokens can be made from the 16 hex digits?
2. A committee of 3 is picked from 10 people. How many committees are possible? How many if the 3 get different roles?
3. Two fair dice are rolled. What is the chance of at least one six?
4. $P(A) = 0.5$, $P(B) = 0.4$ and $P(A \cup B) = 0.7$. Are A and B independent?

<details><summary>Answers</summary>

1. $16^6 = 16{,}777{,}216$.
2. $\binom{10}{3} = 120$. With roles: $10 \cdot 9 \cdot 8 = 720$ (each committee in $3! = 6$ orders).
3. $1 - (5/6)^2 = 11/36 \approx 0.306$.
4. $P(A \cap B) = 0.5 + 0.4 - 0.7 = 0.2 = 0.5 \times 0.4$. Yes, they are independent.

</details>

## Practice

- **Exercise:** [01_counting_and_probability.py](../exercises/01_counting_and_probability.py)
- **Problems:** the 18.05 problem set that goes with readings 1b and 2
- **Cards:** [anki/cards/01-counting-and-probability.yaml](../anki/cards/01-counting-and-probability.yaml)

**Sources:** 18.05 readings 1b and 2. The keyspace and birthday-bound applications are standard results, worked here.
