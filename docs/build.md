# Build

The scripts in [build/](../build/):

| Script | Does |
|---|---|
| `build_deck.py` | Builds `dist/ai-foundations.apkg` from `anki/cards/` |
| `make_exercises.py` | Writes the blank `exercises/NN_*.py` files from `exercises/solutions/` |
| `make_figures.py` | Draws every diagram in `lessons/images/` |
| `make_site.py` | Assembles the website source in `build/site_src/` for MkDocs (see [Website](#website)) |
| `check.py` | Runs all checks; must pass before a commit |
| `check_links.py` | Checks that every relative link in the markdown files resolves |
| `units.py` | The unit list everything else follows |

```sh
pip install -r build/requirements.txt
python build/make_figures.py && python build/make_exercises.py && python build/build_deck.py
python build/check.py
```

## Website

The lessons and docs are also published as a website, built with [MkDocs](https://www.mkdocs.org/) and the [Material theme](https://squidfunk.github.io/mkdocs-material/) from `mkdocs.yml`. The repository's markdown stays the single source: `build/make_site.py` copies the pages into `build/site_src/`, points links to files the site doesn't include (exercises, cards) at GitHub, and turns the hidden self-check answers into collapsible boxes. `build/site/extra.css` and `build/site/mathjax.js` set the diagram background and the math rendering.

The site's **Flashcards** page shows the same cards as the deck, for review in the browser: `build/flashcards.py` turns the cards in `anki/cards/` into `assets/flashcards.json` (one flashcard per cloze, in the same subdecks and order as the Anki deck), and `build/site/flashcards.js` and `build/site/flashcards.css` run the page. These three files are shared with the other course websites and kept identical in each repository; course-specific settings stay in `build/make_site.py`.

```sh
python build/make_site.py && mkdocs serve    # live preview at http://127.0.0.1:8000
```

On every push to `main`, [.github/workflows/pages.yml](../.github/workflows/pages.yml) runs `check_links.py` and `check.py`, builds the site and deploys it to GitHub Pages. It needs one setting: **Settings → Pages → Source: GitHub Actions**.

## Anki deck structure

```
AI Foundations
  1 Probability and statistics
    01 Counting and probability
    …
  2 Linear algebra
  3 Gradients
```

Every card is tagged `unit-NN`, `part-N` and its type, and arrives **suspended**; unsuspend a unit when it is reached ([Anki settings](../lessons/README.md#anki-settings)). Math uses Anki's MathJax: `\( … \)` inline, `\[ … \]` displayed.

## Card schema (`anki/cards/NN-<unit>.yaml`, under `notes:`)

| Key | Required | Notes |
|---|---|---|
| `id` | yes | Stable, unique, never reused (e.g. `u02-bayes`). Changing it creates a new card |
| `type` | yes | `fact`, `concept` or `formula` |
| `source` | yes | The reading or chapter it comes from |
| `extra` | no | Shown on the back |
| `tags` | no | Extra tags: `ml` and `security` mark direct applications |

| Type | Fields | Rules |
|---|---|---|
| `fact` | `text` | Anki cloze syntax, `{{c1::...}}`. One fact per cloze. Inside a cloze, never let math end in `}}`: write `} }` |
| `concept` | `prompt`, `answer` | Ask *why*, *when* or *which tool*, not a bare definition |
| `formula` | `prompt`, `formula`, `example` (optional) | The formula plus one worked example |

Only formulas, definitions and "which tool when" facts go in the deck; worked problems stay in the exercises and problem sets.
