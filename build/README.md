# Build

| Script | Does |
|---|---|
| `build_deck.py` | Builds `dist/ai-foundations.apkg` from `cards/` |
| `make_exercises.py` | Writes the blank `exercises/NN_*.py` files from `exercises/solutions/` |
| `make_figures.py` | Draws every diagram in `lessons/images/` |
| `check.py` | Runs all checks; must pass before a commit |
| `units.py` | The unit list everything else follows |

```sh
pip install -r build/requirements.txt
python build/make_figures.py && python build/make_exercises.py && python build/build_deck.py
python build/check.py
```

## Anki deck structure

```
AI Foundations
  1 Probability and statistics
    01 Counting and probability
    …
  2 Linear algebra
  3 Gradients
```

Every card is tagged `unit-NN`, `part-N` and its type, and arrives **suspended**; unsuspend a unit when it is reached ([methodology](../docs/methodology.md#anki-settings)). Math uses Anki's MathJax: `\( … \)` inline, `\[ … \]` displayed.

## Card schema (`cards/NN-<unit>.yaml`, under `notes:`)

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

Only formulas, definitions and "which tool when" facts go in the deck; worked problems stay in the exercises and problem sets. New cards beyond the first set come from the [error log](../error-log/README.md) repeat rule.
