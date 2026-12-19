# Methodology

**Goal:** see [Goal and how it's measured](../README.md#goal-and-how-its-measured) in the README.

## How this differs from the other courses

The Part 107 and ham courses prepare for a pass/fail exam with a fixed question set. This course has no single exam and no question pool. Most of the subject is skill (setting up and solving a problem), not recall. So:

- **Practice problems are the core of the course,** not just a check, because solving problems is the skill being trained.
- **Anki holds only what has to be recalled on demand:** formulas, definitions and the "when to use what" facts. It never holds worked problems.
- **Every unit is studied in full.** Each lesson builds its ideas from intuition (see [lesson format](#lesson-format)).

## The loop for each unit

1. Read the lesson (30–60 minutes). Go to the named source reading only where the lesson is not enough.
2. Do the self-check questions without looking.
3. Do the Python exercise until its checks pass (see [exercises/](../exercises/README.md)).
4. Do the practice problems the lesson lists from the source's problem sets or chapter exercises, and mark them.
5. Unsuspend the unit's cards in Anki (see [below](#anki-settings)).

When a part's units are done, take its final exam.

## Final exams

| Part | Final |
|---|---|
| 1. Probability and statistics | The 18.05 final exam |
| 2. Linear algebra | The 18.06 final exam |
| 3. Gradients | MML chapter 5 and 7 end-of-chapter exercises, plus the unit 16 build |

Each final is taken timed and closed-book, and marked with the official solutions. Links are in [docs/sources.md](sources.md). Exam files are downloaded to the owner's machine, not into the repository.

The score is recorded as a percentage in the [README results table](../README.md#goal-and-how-its-measured), so parts can be compared. A target score has not been set yet.

On 2026-12-19 the owner dropped the diagnostic exam before each part (which sorted units into skim or study), the written error log and the missed-problems guide with its repeat rule.

## Anki settings

The deck is split into the three parts, and each part into its units. Cards for a unit start **suspended** and are unsuspended when the unit is reached, so new cards always follow the lessons.

- New cards/day: 20 (a unit has 6–10 cards, so they all arrive the day the unit is unsuspended)
- Maximum reviews/day: 9999 (never let reviews pile up)
- FSRS on, desired retention **0.90**. The goal is to keep the material for the master's program, not to pass one exam.
- To unsuspend a unit: in the browser, search `tag:unit-03` (for unit 3), select all, *Toggle Suspend*.

## Pace

Pace changes with available time and priority, so the course has no calendar. Two levels:

- **Active weeks:** work through units with the loop above. A unit takes roughly 2–4 hours.
- **Busy weeks:** Anki reviews only (about 5–15 minutes a day), so nothing learned is lost while school comes first.

Study hours for each part are noted in the [course measures](../README.md#goal-and-how-its-measured) when the part is finished; Anki's stats give the review time.

## Lesson format

Each lesson opens with a concrete question, builds the idea from intuition and a picture before the formula, explains why each step works, works examples by hand, and returns to answer the question. On 2026-12-19 the owner asked for this fuller format; it replaced short refresher lessons.

## GRE

Most of GRE Quant (arithmetic, algebra, data analysis, probability) is covered along the way. If a target program requires the GRE, a free official POWERPREP practice test ([ETS](https://www.ets.org/gre/test-takers/general-test/prepare/test-structure.html)) shows what is left.
