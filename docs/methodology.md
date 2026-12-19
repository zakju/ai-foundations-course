# Methodology

**Goal:** see [Goal and how it's measured](../README.md#goal-and-how-its-measured) in the README.

## How this differs from the other courses

The Part 107 and ham courses prepare for a pass/fail exam with a fixed question set. This course has no single exam and no question pool. Most of the subject is skill (setting up and solving a problem), not recall, and it was learned once before. So:

- **Practice problems are the core of the course,** not just a check, because solving problems is the skill being trained.
- **Anki holds only what has to be recalled on demand:** formulas, definitions and the "when to use what" facts. It never holds worked problems.
- **Repeated mistakes decide what gets more study.** A mistake that happens a second time becomes a card or a note in the lesson ([missed problems](#missed-problems)).
- **Lessons aim for understanding; diagnostics decide what gets skipped.** Each lesson builds its ideas from intuition (see [lessons/](../lessons/README.md)), but a unit the diagnostic shows is still known is skimmed, not retaught.

## The loop for each part

1. **Diagnostic.** Take the part's diagnostic exam, timed and closed-book (see [below](#diagnostics-and-finals)). Mark it with the official solutions and record the score in the [README results table](../README.md#goal-and-how-its-measured).
2. **Sort the units.** For each unit, look at the diagnostic questions it covers:
   - all correct → **skim**: read the lesson's *Must know* box, do the self-check and the exercise, unlock its cards
   - any miss → **study**: the full lesson, the source reading it names, the exercise and the practice problems
3. **Work the units in order.** For each unit:
   1. Read the lesson (30–60 minutes). Go to the named source reading only where the lesson is not enough.
   2. Do the self-check questions without looking.
   3. Do the Python exercise until its checks pass (see [exercises/](../exercises/README.md)).
   4. Do the practice problems the lesson lists from the source's problem sets or chapter exercises, and mark them.
   5. For each miss, name its cause and apply the fix ([below](#missed-problems)).
   6. Unsuspend the unit's cards in Anki (see [below](#anki-settings)).
4. **Final.** Take the part's final exam under the same conditions as the diagnostic. Record the score.

## Missed problems

Each miss is matched to one cause, which points to the fix:

| Cause | Meaning | Usual fix |
|---|---|---|
| Concept | Did not know what to do, or why | Reread the lesson section; if it repeats, add a `concept` card |
| Formula | Knew the approach, could not recall the formula | Add or fix a `formula` card |
| Setup | Knew the math, set the problem up wrong (wrong event, wrong distribution, wrong matrix shape) | Add a "which tool when" `concept` card, or a line to the lesson's *Common traps* |
| Slip | Arithmetic or algebra error | Nothing, unless the same slip repeats |
| Misread | Answered a different question | Nothing, unless it repeats |
| Code | Math right, Python wrong (axis, shape, off-by-one) | A note in the exercise file |

**The repeat rule:** a single miss needs no new card. When the same cause hits the same idea a second time, the fix in the last column is made. This keeps the deck small and aimed at real weak spots. (On 2026-12-19 the owner dropped the written error log; misses are no longer recorded.)

## Diagnostics and finals

| Part | Diagnostic | Final |
|---|---|---|
| 1. Probability and statistics | An 18.05 Exam 1 or practice exam (units 1–5), then before unit 6 an Exam 2 or practice exam (units 6–8) | The 18.05 final exam |
| 2. Linear algebra | 18.06 Exams 1–3, each taken just before the units it covers (Exam 1: units 9–11; Exam 2: unit 12; Exam 3: units 13–14). Check each exam's topics against the units first. | The 18.06 final exam |
| 3. Gradients | MML end-of-chapter exercises for chapter 5, first half | MML chapter 5 second half and chapter 7 exercises, plus the unit 16 build |

Links are in [docs/sources.md](sources.md). Exam files are downloaded to the owner's machine, not into the repository. A practice exam used as a diagnostic is never reused as the final.

Scores are recorded as a percentage, so parts can be compared. The diagnostic score shows the starting point; the final shows whether the part is done. A target score has not been set yet.

## Anki settings

The deck is split into the three parts, and each part into its units. Cards for a unit start **suspended** and are unsuspended when the unit is reached, so new cards always follow the lessons.

- New cards/day: 20 (a unit has 6–10 cards, so they all arrive the day the unit is unsuspended)
- Maximum reviews/day: 9999 (never let reviews pile up)
- FSRS on, desired retention **0.90**. The goal is to keep the material for the master's program, not to pass one exam.
- To unsuspend a unit: in the browser, search `tag:unit-03` (for unit 3), select all, *Toggle Suspend*.

## Pace

Pace changes with available time and priority, so the course has no calendar. Two levels:

- **Active weeks:** work through units with the loop above. A unit takes roughly 2–4 hours when studied in full and under an hour when skimmed.
- **Busy weeks:** Anki reviews only (about 5–15 minutes a day), so nothing learned is lost while school comes first.

Study hours for each part are noted in the [course measures](../README.md#goal-and-how-its-measured) when the part is finished; Anki's stats give the review time.

## Lesson format

Each lesson opens with a concrete question, builds the idea from intuition and a picture before the formula, explains why each step works, works examples by hand, and returns to answer the question. On 2026-12-19 the owner asked for this fuller format; it replaced short refresher lessons.

## GRE

Most of GRE Quant (arithmetic, algebra, data analysis, probability) is covered along the way. If a target program requires the GRE, a free official POWERPREP practice test ([ETS](https://www.ets.org/gre/test-takers/general-test/prepare/test-structure.html)) shows what is left.
