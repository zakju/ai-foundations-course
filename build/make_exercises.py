#!/usr/bin/env python3
"""Generate the blank exercise files from the solutions.

exercises/solutions/NN_*.py is the single source. Every block between `# SOLUTION`
and `# END SOLUTION` is replaced with `raise NotImplementedError("TODO")`, at the same
indent, and written to exercises/NN_*.py.

Usage:
    python build/make_exercises.py           # write the files
    python build/make_exercises.py --check   # exit 1 if any file is out of date
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOLUTIONS = ROOT / "exercises" / "solutions"
BLOCK = re.compile(r"^([ \t]*)# SOLUTION\n.*?^[ \t]*# END SOLUTION\n", re.S | re.M)


def blank(text: str) -> str:
    return BLOCK.sub(lambda m: f'{m.group(1)}raise NotImplementedError("TODO")\n', text)


def main() -> int:
    stale = []
    for src in sorted(SOLUTIONS.glob("[0-9][0-9]_*.py")):
        dst = ROOT / "exercises" / src.name
        out = blank(src.read_text())
        if "--check" in sys.argv:
            if not dst.exists() or dst.read_text() != out:
                stale.append(dst.name)
        else:
            dst.write_text(out)
            print(f"exercises/{dst.name}")
    if stale:
        print("Out of date (run build/make_exercises.py):", ", ".join(stale))
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
