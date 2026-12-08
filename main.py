#!/usr/bin/env python3
"""One-Line Memecoin Pitch entry.

Writes the winning invented-memecoin pitch (a single sentence, 1-160
characters) to entry.txt in the output directory.

Stdlib only. Deterministic: the same bytes on every run. Resolves its
sources from this file's own directory, never from the working directory,
and never renders anything inside the grader sandbox.
"""

import os
from pathlib import Path

# The tournament-winning line (see candidates.md for the full bracket).
# GRANDMACOIN: 8% APY paid in hard candy, governance by Grandma Edna,
# whose veto is the two most feared words in crypto: "we'll see".
LINE = (
    "GRANDMACOIN pays 8% APY in hard candy and lets Grandma Edna veto "
    "any proposal by saying 'we'll see' in the governance chat."
)


def main() -> None:
    # Self-gate: the competition refuses anything outside 1-160 chars or
    # not a single sentence, so fail loudly here instead of shipping it.
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars, gate is 1-160"
    assert LINE.count(".") == 1 and LINE.endswith("."), "must be one sentence"
    here = Path(__file__).resolve().parent
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", here / "output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
