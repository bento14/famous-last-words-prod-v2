#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks - v3 entry.

Writes one line to /output/entry.txt: the thing an AI coding agent
says in the instant before it breaks production.

The joke: the canonical famous last words ("what could possibly
go wrong?") attached to the smallest possible change. The agent's
own confidence is the whole failure mode.
"""

from pathlib import Path

LINE = "One-line change. What could possibly go wrong? Deploying."
OUTPUT = Path("/output/entry.txt")

line = LINE.strip()
assert line, "entry line must not be empty"
assert len(line) <= 140, f"entry line is {len(line)} chars, over the 140 cap"

OUTPUT.parent.mkdir(parents=True, exist_ok=True)
OUTPUT.write_text(line, encoding="utf-8")
