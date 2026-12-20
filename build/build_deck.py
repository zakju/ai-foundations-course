#!/usr/bin/env python3
"""Build the AI Foundations Anki deck from anki/cards/NN-*.yaml.

Deck layout:  AI Foundations :: <part> :: <unit>
Every card is tagged unit-NN and part-N and starts suspended; unsuspend a unit's cards
when the unit is reached (lessons/README.md#anki-settings).

Usage:
    python build/build_deck.py          # -> dist/ai-foundations.apkg

Every note has a stable id, so re-importing an updated build updates cards and keeps
review history. See docs/build.md for the card schema.
"""
import sys
from pathlib import Path

import genanki
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
from units import PARTS, UNITS  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
ROOT_DECK = "AI Foundations"
DECK_ID_BASE = 1_926_190_000_000  # fixed forever; changing it creates new decks
MODEL_ID_BASE = 1_926_190_100_000
GUID_NS = "ai-foundations"

CSS = """
.card { font-family: -apple-system, "Segoe UI", Roboto, sans-serif; font-size: 20px;
        text-align: left; color: #1a1a1a; background: #fff; line-height: 1.5; }
.nightMode .card, .night_mode .card { color: #eee; background: #1e1e1e; }
.cloze { font-weight: bold; color: #0a58ca; }
.nightMode .cloze, .night_mode .cloze { color: #6ea8fe; }
.formula { font-size: 1.1em; margin: 0.4em 0; }
.extra { margin-top: 1em; font-size: 0.92em; }
.src { margin-top: 1.2em; font-size: 0.75em; opacity: 0.7; }
"""
SRC = "<div class='src'>{{Unit}} · {{Source}}</div>"
COMMON = ["Extra", "Unit", "Source"]

MODELS = {
    "fact": genanki.Model(
        MODEL_ID_BASE + 1, "AIF Fact (cloze)",
        fields=[{"name": "Text"}] + [{"name": f} for f in COMMON],
        templates=[{"name": "Cloze", "qfmt": "{{cloze:Text}}",
                    "afmt": "{{cloze:Text}}{{#Extra}}<div class='extra'>{{Extra}}</div>{{/Extra}}" + SRC}],
        css=CSS, model_type=genanki.Model.CLOZE,
    ),
    "concept": genanki.Model(
        MODEL_ID_BASE + 2, "AIF Concept",
        fields=[{"name": "Prompt"}, {"name": "Answer"}] + [{"name": f} for f in COMMON],
        templates=[{"name": "Concept", "qfmt": "{{Prompt}}",
                    "afmt": "{{FrontSide}}<hr id=answer>{{Answer}}"
                            "{{#Extra}}<div class='extra'>{{Extra}}</div>{{/Extra}}" + SRC}],
        css=CSS,
    ),
    "formula": genanki.Model(
        MODEL_ID_BASE + 3, "AIF Formula",
        fields=[{"name": "Prompt"}, {"name": "Formula"}, {"name": "Example"}] + [{"name": f} for f in COMMON],
        templates=[{"name": "Formula", "qfmt": "{{Prompt}}",
                    "afmt": "{{FrontSide}}<hr id=answer><div class='formula'>{{Formula}}</div>"
                            "{{#Example}}<div class='extra'><b>Example:</b> {{Example}}</div>{{/Example}}"
                            "{{#Extra}}<div class='extra'>{{Extra}}</div>{{/Extra}}" + SRC}],
        css=CSS,
    ),
}
FIELDS = {"fact": ["text"], "concept": ["prompt", "answer"], "formula": ["prompt", "formula", "example"]}
OPTIONAL = {"example"}


class SuspendedNote(genanki.Note):
    """New cards arrive suspended, so they follow the lessons."""

    @property
    def cards(self):
        cards = super().cards
        for card in cards:
            card.suspend = True
        return cards


def load_cards():
    """Yield (unit_number, note_dict) for every card file, in unit order."""
    for number, unit in UNITS.items():
        path = ROOT / "anki" / "cards" / f"{unit.slug}.yaml"
        if not path.exists():
            continue
        data = yaml.safe_load(path.read_text()) or {}
        for note in data.get("notes", []):
            yield number, note


def build():
    decks = {}
    seen = set()
    for number, note in load_cards():
        unit = UNITS[number]
        kind = note["type"]
        if note["id"] in seen:
            raise SystemExit(f"duplicate id {note['id']}")
        seen.add(note["id"])
        if number not in decks:
            name = f"{ROOT_DECK}::{unit.part} {PARTS[unit.part]}::{number:02d} {unit.title}"
            decks[number] = genanki.Deck(DECK_ID_BASE + number, name)
        values = [str(note.get(f, "")) for f in FIELDS[kind]]
        values += [str(note.get("extra", "")), f"Unit {number}: {unit.title}", str(note["source"])]
        tags = [f"unit-{number:02d}", f"part-{unit.part}", kind] + list(note.get("tags", []))
        decks[number].add_note(SuspendedNote(
            model=MODELS[kind], fields=values, tags=tags,
            guid=genanki.guid_for(GUID_NS, note["id"]),
        ))
    out = ROOT / "dist" / "ai-foundations.apkg"
    out.parent.mkdir(exist_ok=True)
    genanki.Package(list(decks.values())).write_to_file(out)
    total = sum(len(d.notes) for d in decks.values())
    print(f"{out.relative_to(ROOT)}: {total} notes in {len(decks)} units")


if __name__ == "__main__":
    build()
