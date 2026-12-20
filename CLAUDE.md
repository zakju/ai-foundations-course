# AI Foundations Course: Instructions for Claude

A self-built course in the math behind machine learning (probability and statistics, linear algebra, gradients), practiced in Python, with lessons, exercises and an Anki deck. The structure is set by the study goals, not the engineering methodology of the project repositories.

## Working rules

- **Commits:** author `zakju <366307772+zakju@users.noreply.github.com>`; end every commit message with `Co-authored-by: Claude <noreply@anthropic.com>`.
- **Pushing:** commit locally, then wait. When the owner says "push", push the commits straight to `main`, with no pull request and no manual merge, so the site deploys. (Owner's decision, 2026-12-20; it replaced pushing a branch and opening a pull request for the owner to merge.)
- **Records are the owner's:** log only what the owner reported or what a source states. Never fill in scores, study times or results that weren't given; write "Not recorded" instead.
- **Decisions change:** when the owner revises a decision, update every place that states it and note what it replaced. Don't add tools, topics or options the owner hasn't considered.

## Writing

- **No first person** anywhere in the repository (no "I", "my", "we", "our"). Write in plain, professional third person, so the repository reads as a portfolio and can become a group project.
- **One fact, one place:** state each fact once and link to it elsewhere; avoid repeating content across files.
- **Cite sources** for every lesson, using [docs/sources.md](docs/sources.md).
- Before committing, check that every relative link resolves (`python build/check_links.py`), that `python build/check.py` passes, and that no file contradicts another.

## Publishing safely

The repository is public, so nothing goes in that could be used against the owner or the project:

- No account names, addresses, school records, grades or other personal information
  - Exception (owner's decision, 2026-12-20): the "free resource" note on the website's home page (`lessons/README.md`) credits the owner by the GitHub handle `zakju`. This applies to that note only; it replaced the anonymous "its author".
- Third-party material (MIT OpenCourseWare, the *Mathematics for Machine Learning* book) is linked, not copied: write lessons, examples and problems in original words. Exam and problem-set files stay on the owner's machine. The terms are in [docs/sources.md](docs/sources.md#credits-and-reuse).
- Original content is licensed CC BY-SA 4.0 and code MIT; see [LICENSE-CONTENT](LICENSE-CONTENT) and [LICENSE](LICENSE). (Owner's decision, 2026-12-20, so the courses are free and open and can reuse other open material; it replaced CC BY-NC-ND 4.0.)
- Third-party material copied in must allow it: public domain, CC0, CC BY or CC BY-SA for content; MIT, BSD, Apache or similar for code, with the author and source credited. Non-commercial (NC) or no-derivatives (ND) material is linked, never copied.

## Repository-specific rules

- **Anki folder:** The card files live in `anki/cards/`; the build scripts read them from there, and no deck sources sit in the repository root. This is the standard layout for every course repository, including new ones (owner's decision, 2026-12-20; it replaced card folders in the root).
- **Sources:** MIT 18.05 (probability and statistics), MIT 18.06 (linear algebra exams) and *Mathematics for Machine Learning* are the primary sources; each lesson names the readings it follows.
- **Exercises:** solutions in `exercises/solutions/` are the single source; `build/make_exercises.py` generates the blank exercise files from them. Edit the solution, then regenerate.
- **Figures:** `build/make_figures.py` draws every diagram in `lessons/images/`. Edit the script, not the SVG.
