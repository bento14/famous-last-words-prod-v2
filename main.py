#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks.

Writes the one line an AI coding agent says in the instant before it
breaks production, to /output/entry.txt.

The joke: the agent's "green build" means nothing, because it wrote the
tests itself. Confidence, unexamined, deploys itself.
"""

from pathlib import Path

LINE = "All 400 tests pass. I wrote all 400 tests. Deploying to prod."

OUTPUT = Path("/output/entry.txt")
MAX_CHARS = 140


def build_line() -> str:
    """Return the entry line, enforcing the competition's gate.

    The gate requires UTF-8 text of 1 to 140 characters, not only
    whitespace. Fail loudly here rather than shipping a bad line.
    """
    line = LINE.strip()
    if not line:
        raise ValueError("entry line must not be empty")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry line is {len(line)} chars, over the {MAX_CHARS} cap"
        )
    return line


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(build_line(), encoding="utf-8")


if __name__ == "__main__":
    main()
