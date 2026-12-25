# AI Foundations Course

A self-built course in the math behind machine learning (probability and statistics, linear algebra and gradients), practiced in Python.

> **No longer updated (since December 2026).** Errors may remain. If a lesson disagrees with the source it names, the source is right.
>
> **Superseded by [Meletria](https://www.meletria.com).** Its math course starts with fractions and is planned to reach the topics of this one, most of which are not online there yet (December 2026). Meletria is an invite-only beta for now; this course stays free to read.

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

Read the lesson, practise with its exercise, then review its cards. The study loop, the pace and the Anki settings are on the [course home page](lessons/README.md#how-to-study).

## Goal and how it's measured

The course covers the math that machine learning builds on: probability and statistics, linear algebra and gradients.

Results are recorded in this table as they come in.

| Goal | Measured by | Result |
|---|---|---|
| Know the math | Final exam score for each part ([which exams](#final-exams)) | Not recorded |
| Use the math in code | The three builds pass their checks | Not recorded |
| Keep it | Anki card retention 3 and 12 months after finishing | Not recorded |
| Spend time where it pays | Study hours per part, noted here when the part is finished (Anki's stats give the review time) | Not recorded |

### Final exams

| Part | Final |
|---|---|
| 1. Probability and statistics | The 18.05 final exam |
| 2. Linear algebra | The 18.06 final exam |
| 3. Gradients | MML chapter 5 and 7 end-of-chapter exercises, plus the unit 16 build |

Each final is taken timed and closed-book once the part's units are done, and marked with the official solutions. Links are in [docs/sources.md](docs/sources.md). Exam files are downloaded to the owner's machine, not into the repository. The score is recorded as a percentage in the table above, so parts can be compared. A target score has not been set yet.

On 2026-12-19 the owner dropped the diagnostic exam before each part (which sorted units into skim or study), the written error log and the missed-problems guide with its repeat rule. Every unit is studied in full.

## Setup

Python 3.10 or newer:

```sh
pip install -r requirements.txt
python exercises/01_counting_and_probability.py
```

Other ways to run the exercises (VS Code, Google Colab) and the Anki deck are covered in [docs/exercises.md](docs/exercises.md#setup). Changing the course itself (cards, diagrams, website) is covered in [docs/build.md](docs/build.md).

## License and credits

Free and open: content [CC BY-SA 4.0](LICENSE-CONTENT), code [MIT](LICENSE). Code means the source code in `build/`, `exercises/` and `.github/`; everything else original (lessons, cards, diagrams, documents) is content. The course builds on MIT OpenCourseWare 18.05 and 18.06 and on *Mathematics for Machine Learning* by Deisenroth, Faisal and Ong, which are linked, not copied ([credits](docs/sources.md#credits-and-reuse)). Built with AI assistance ([details](docs/ai-use.md)).
