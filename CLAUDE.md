# AI Foundations Course: Instructions for Claude

A self-built refresher course in the math behind machine learning (probability and statistics, linear algebra, gradients), practiced in Python, with lessons, an Anki deck and an error log. The structure is set by the study goals, not the engineering methodology of the project repositories.

## Working rules

- **Commits:** author `zakju <366307772+zakju@users.noreply.github.com>`; end every commit message with `Co-authored-by: Claude <noreply@anthropic.com>`.
- **Pushing:** commit locally, then wait. Push only when the owner says "push".
- **Records are the owner's:** log only what the owner reported or what a source states. Never fill in scores, study times or results that weren't given; write "Not recorded" instead.
- **Decisions change:** when the owner revises a decision, update every place that states it and note what it replaced. Don't add tools, topics or options the owner hasn't considered.

## Writing

- **No first person** anywhere in the repository (no "I", "my", "we", "our"). Write in plain, professional third person, so the repository reads as a portfolio and can become a group project.
- **One fact, one place:** state each fact once and link to it elsewhere; avoid repeating content across files.
- **Cite sources** for every lesson, using [docs/sources.md](docs/sources.md).
- Before committing, check that every relative link resolves, that `python build/check.py` passes, and that no file contradicts another.

## Publishing safely

The repository is private while it is built and is meant to become public, so nothing goes in that could be used against the owner or the project:

- No account names, addresses, school records, grades or other personal information
- Third-party material (MIT OpenCourseWare, the *Mathematics for Machine Learning* book) is linked, not copied: write lessons, examples and problems in original words. Exam and problem-set files stay on the owner's machine. The terms and the rule for any future copied MIT material are in [docs/sources.md](docs/sources.md#credits-and-reuse).
- Original work is licensed CC BY 4.0 (content) and MIT (code); see [LICENSE-CONTENT.md](LICENSE-CONTENT.md).

## Repository-specific rules

- **Sources:** MIT 18.05 (probability and statistics), MIT 18.06 (linear algebra exams) and *Mathematics for Machine Learning* are the primary sources; each lesson names the readings it follows.
- **Exercises:** solutions in `exercises/solutions/` are the single source; `build/make_exercises.py` generates the blank exercise files from them. Edit the solution, then regenerate.
- **Figures:** `build/make_figures.py` draws every diagram in `lessons/images/`. Edit the script, not the SVG.
