# AI Foundations Course

**[Read the course as a website →](https://zakju.github.io/ai-foundations-course/)** Lessons with rendered math, diagrams, search and dark mode. The link is also under *About* at the top right of the repository page. How the site is built: [build/README.md](build/README.md#website).

A self-built course in the math behind machine learning: **probability and statistics**, then **linear algebra**, then **gradients**, each practiced in Python. It prepares for a master's program in AI or cybersecurity, where these subjects are the usual prerequisites and where anomaly detection, threat analytics and ML-based security all rely on them.

Both statistics and linear algebra were taken years ago, so the lessons rebuild each idea instead of assuming it is remembered: they start from a concrete question, explain the idea in plain words and pictures before the formula, show why each step works and work examples by hand (see [lessons/](lessons/README.md)). A diagnostic exam at the start of each part still decides which units are skimmed and which are studied in full.

## Goal

1. **Meet the math prerequisites** of an AI master's program: probability and statistics, linear algebra, and the multivariable calculus behind model training.
2. **Use the math in code:** build linear regression, PCA and a gradient-descent classifier from scratch in NumPy.
3. **Keep it:** the formulas and definitions stay available for the master's program, not just until the last exam.
4. **Spend time where it pays:** study only what the diagnostics and the error log show is weak.

## Evaluating the course

The course works if it meets all four goals. Each is checked with a number:

| Goal | Measure | Where it's recorded | Result |
|---|---|---|---|
| Prerequisites | Final exam score for each part, against its diagnostic score ([how](docs/methodology.md#diagnostics-and-finals)) | [error-log/](error-log/README.md#score-log) | Not recorded |
| Use it in code | The three from-scratch builds pass their checks (units [12](lessons/12-projections-and-least-squares.md), [14](lessons/14-svd-and-pca.md), [16](lessons/16-gradient-descent.md)) | This table | Not recorded |
| Keep it | Card retention (Anki stats) 3 and 12 months after finishing | This table | Not recorded |
| Time where it pays | Study hours per part (Anki stats plus a weekly note in the error log), and how many units the diagnostics let be skimmed | [error-log/](error-log/README.md#study-time) | Not recorded |

## How it works

Each of the 16 units has a short lesson with diagrams, a Python exercise with built-in checks, and Anki cards for its formulas and definitions. Missed problems go into an error log, and a mistake that repeats becomes a new card. The full loop, the Anki settings and how pace adapts to available time are in [docs/methodology.md](docs/methodology.md).

| Part | Units | Follows |
|---|---|---|
| 1. Probability and statistics | 1–8 | MIT 18.05 |
| 2. Linear algebra | 9–14 | *Mathematics for Machine Learning*, chapters 2–4 and 10; MIT 18.06 exams |
| 3. Gradients | 15–16 | *Mathematics for Machine Learning*, chapters 5 and 7 |

The unit list is in [lessons/README.md](lessons/README.md) and the sources in [docs/sources.md](docs/sources.md).

**GRE note:** most of GRE Quant (arithmetic, algebra, data analysis, probability) is covered along the way. If a target program requires the GRE, a free official POWERPREP practice test ([ETS](https://www.ets.org/gre/test-takers/general-test/prepare/test-structure.html)) shows what is left.

## Layout

| Folder | Contents |
|---|---|
| [lessons/](lessons/README.md) | One lesson per unit, with diagrams in `images/` |
| [exercises/](exercises/README.md) | One Python exercise per unit, with checks; solutions in `solutions/` |
| [cards/](cards/) | Anki cards, one YAML file per unit |
| [error-log/](error-log/README.md) | Exam scores, missed problems, study time |
| [docs/](docs/) | Methodology, sources, AI use |
| [build/](build/README.md) | Deck build, figure and exercise generators, checks |

## Setup

**Required:** Python 3.10 or newer, plus the packages in [requirements.txt](requirements.txt): NumPy, Matplotlib and Jupyter.

```sh
python -m venv .venv
.venv\Scripts\activate          # Windows; on macOS or Linux: source .venv/bin/activate
pip install -r requirements.txt
python exercises/01_counting_and_probability.py
```

**Recommended editor:** [VS Code](https://code.visualstudio.com/) with the Python and Jupyter extensions. Exercises are plain `.py` files: run one with the Run button, or load it into a notebook with `%run exercises/01_counting_and_probability.py` to experiment and plot next to it. Any editor that runs Python works.

**No-install alternative:** [Google Colab](https://colab.research.google.com/) runs notebooks in the browser with NumPy and Matplotlib preinstalled. Upload an exercise file and `%run` it. Check that `numpy.__version__` is 2.0 or newer, or run `!pip install -U numpy`.

**Anki:** import `ai-foundations.apkg` (see Build) into [Anki](https://apps.ankiweb.net/).

## Build

For changing the course rather than studying it:

```sh
pip install -r build/requirements.txt
python build/build_deck.py       # → dist/ai-foundations.apkg
python build/check.py            # cards valid, solutions pass, links resolve
```

Import the `.apkg` into Anki. Re-importing an updated build updates cards and keeps review history.

## Status

- [x] Plan, methodology and evaluation
- [x] Part 1 lessons, exercises and cards (units 1–8)
- [x] Part 2 lessons, exercises and cards (units 9–14)
- [x] Part 3 lessons, exercises and cards (units 15–16)
- [ ] Part 1 diagnostic
- [ ] Study

## License and credits

All original work, content and code: [CC BY-NC-SA 4.0](LICENSE), the same terms as MIT OpenCourseWare. The course builds on MIT OpenCourseWare 18.05 and 18.06 and on *Mathematics for Machine Learning* by Deisenroth, Faisal and Ong, which are linked, not copied; see [Credits and reuse](docs/sources.md#credits-and-reuse).

*Built with AI assistance; see [docs/ai-use.md](docs/ai-use.md).*
