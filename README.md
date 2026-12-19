# AI Foundations Course

A self-built course in the math behind machine learning (probability and statistics, linear algebra and gradients), practiced in Python.

## 📖 [Open the course website →](https://zakju.github.io/ai-foundations-course/) <!-- repo-only -->

The website is the easiest way to read the lessons, with rendered math, diagrams, search and dark mode. <!-- repo-only -->

## What's inside

16 units in three parts. Each unit has a lesson, a Python exercise with built-in checks, and Anki cards for the formulas worth remembering.

| Part | Units | Follows |
|---|---|---|
| 1. Probability and statistics | [1–8](lessons/README.md) | MIT 18.05 |
| 2. Linear algebra | [9–14](lessons/README.md) | *Mathematics for Machine Learning* ch. 2–4, 10; MIT 18.06 exams |
| 3. Gradients | [15–16](lessons/README.md) | *Mathematics for Machine Learning* ch. 5, 7 |

Three units end in a from-scratch build in NumPy: linear regression (unit 12), PCA (unit 14) and a logistic-regression classifier trained by gradient descent (unit 16).

## How to study a unit

1. **Read** the lesson ([unit list](lessons/README.md)).
2. **Practice:** fill in the unit's [exercise](exercises/README.md) until its checks pass, then do the practice problems the lesson lists.
3. **Remember:** unsuspend the unit's Anki cards.

The full study loop, what to do with a missed problem, the skill check that decides which units can be skimmed, and the Anki settings are in the [methodology](docs/methodology.md).

## Goal and how it's measured

The course prepares for a master's program in AI or cybersecurity, where these subjects are the usual prerequisites.

Results are recorded in this table as they come in.

| Goal | Measured by | Result |
|---|---|---|
| Meet the math prerequisites | Diagnostic and final exam scores for each part ([how](docs/methodology.md#diagnostics-and-finals)) | Not recorded |
| Use the math in code | The three builds pass their checks | Not recorded |
| Keep it | Anki card retention 3 and 12 months after finishing | Not recorded |
| Spend time where it pays | Study hours per part, noted here when the part is finished | Not recorded |

## Setup

Python 3.10 or newer:

```sh
pip install -r requirements.txt
python exercises/01_counting_and_probability.py
```

Other ways to run the exercises (VS Code, Google Colab) and the Anki deck are covered in [exercises/](exercises/README.md#setup). Changing the course itself (cards, diagrams, website) is covered in [build/](build/README.md).

## License and credits

Original content and code: [CC BY-NC-SA 4.0](LICENSE). The course builds on MIT OpenCourseWare 18.05 and 18.06 and on *Mathematics for Machine Learning* by Deisenroth, Faisal and Ong, which are linked, not copied ([credits](docs/sources.md#credits-and-reuse)). Built with AI assistance ([details](docs/ai-use.md)).
