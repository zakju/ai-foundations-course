#!/usr/bin/env python3
"""Repository checks. Run before every commit:

    python build/check.py

- cards: schema, unique ids, balanced cloze braces, one file per existing unit
- exercises: every solution passes its own checks; blank files are up to date
- lessons: lessons/README.md links every unit in build/units.py
- links: every relative link and image in every .md file resolves (anchors included)
- writing: no first person in prose
"""
import re
import subprocess
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
from units import UNITS  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
TYPES = {"fact": ["text"], "concept": ["prompt", "answer"], "formula": ["prompt", "formula"]}
errors = []


def fail(msg):
    errors.append(msg)


def check_cards():
    slugs = {u.slug for u in UNITS.values()}
    ids = set()
    for path in sorted((ROOT / "anki" / "cards").glob("*.yaml")):
        if path.stem not in slugs:
            fail(f"{path.name}: no unit with this name in build/units.py")
        notes = (yaml.safe_load(path.read_text()) or {}).get("notes", [])
        for n in notes:
            where = f"{path.name}:{n.get('id', '?')}"
            if n.get("type") not in TYPES:
                fail(f"{where}: bad type {n.get('type')!r}")
                continue
            for key in ["id", "source"] + TYPES[n["type"]]:
                if not n.get(key):
                    fail(f"{where}: missing {key}")
            if n.get("id") in ids:
                fail(f"{where}: duplicate id")
            ids.add(n.get("id"))
            if n["type"] == "fact":
                clozes = re.findall(r"\{\{c\d+::(.*?)\}\}", n["text"])
                if not clozes:
                    fail(f"{where}: fact card without a cloze")
                for c in clozes:
                    if c.count("{") != c.count("}"):
                        fail(f"{where}: cloze closes early inside math: {c!r} (put a space in '}} }}')")
    return len(ids)


def check_exercises():
    for path in sorted((ROOT / "exercises" / "solutions").glob("[0-9][0-9]_*.py")):
        r = subprocess.run([sys.executable, str(path)], capture_output=True, text=True, cwd=ROOT)
        if r.returncode != 0 or "All checks passed" not in r.stdout:
            fail(f"solution {path.name} fails: {(r.stderr or r.stdout).strip().splitlines()[-1:]}")
    r = subprocess.run([sys.executable, str(ROOT / "build" / "make_exercises.py"), "--check"],
                       capture_output=True, text=True)
    if r.returncode != 0:
        fail(r.stdout.strip())


def check_lesson_table():
    table = (ROOT / "lessons" / "README.md").read_text()
    for number, unit in UNITS.items():
        if f"]({unit.slug}.md)" not in table:
            fail(f"lessons/README.md: unit {number} ({unit.slug}.md) missing from the table")


def anchors(md: Path):
    out = set()
    for line in md.read_text().splitlines():
        m = re.match(r"#+\s+(.*)", line)
        if m:
            slug = re.sub(r"[^\w\- ]", "", m.group(1).strip().lower()).replace(" ", "-")
            out.add(slug)
    return out


def check_links():
    link = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)\)")
    for md in ROOT.rglob("*.md"):
        if "dist" in md.parts or ".git" in md.parts:
            continue
        text = re.sub(r"```.*?```", "", md.read_text(), flags=re.S)
        for target in link.findall(text):
            if re.match(r"[a-z]+:", target) or target.startswith("#") and not target[1:]:
                continue
            path, _, anchor = target.partition("#")
            dest = (md.parent / path).resolve() if path else md
            if not dest.exists():
                fail(f"{md.relative_to(ROOT)}: broken link {target}")
            elif anchor and dest.suffix == ".md" and anchor not in anchors(dest):
                fail(f"{md.relative_to(ROOT)}: missing anchor {target}")


FIRST_PERSON = re.compile(r"(?<![Tt]ype )(?<!Testing )\b(I|I'm|I've|we|We|we're|our|Our|us|my|My|me)\b")


def check_writing():
    for md in ROOT.rglob("*.md"):
        if ".git" in md.parts or md.name == "CLAUDE.md":
            continue
        text = md.read_text()
        text = re.sub(r"```.*?```", "", text, flags=re.S)
        text = re.sub(r"\$\$.*?\$\$", "", text, flags=re.S)
        text = re.sub(r"\$[^$\n]+\$", "", text)
        text = re.sub(r"`[^`]+`", "", text)
        text = re.sub(r"\]\([^)]*\)", "]", text)
        for m in FIRST_PERSON.finditer(text):
            line = text[: m.start()].count("\n") + 1
            fail(f"{md.relative_to(ROOT)}:{line}: first person '{m.group(0)}'")


if __name__ == "__main__":
    n = check_cards()
    check_exercises()
    check_lesson_table()
    check_links()
    check_writing()
    for e in errors:
        print("✗", e)
    print(f"{n} cards checked; {len(errors)} problem(s)")
    sys.exit(1 if errors else 0)
