#!/usr/bin/env python3
"""Out-of-Office One-Liner Showdown entry.

Writes one short out-of-office auto-reply line to /output/entry.txt.
The line is a single fixed string: deterministic, no network, no input.
"""

from pathlib import Path

# The line: warm, dry, specific — a person actually away, back Thursday,
# answering in the order the mail made them smile.
LINE = "Gone fishing for signal and sanity. Back Thursday, replies in the order they made me smile."


def main() -> None:
    # Gate: /output/entry.txt must be 1-120 UTF-8 characters, not only
    # whitespace. Fail loudly rather than submit an invalid line.
    if not 1 <= len(LINE) <= 120 or not LINE.strip():
        raise ValueError(f"line is {len(LINE)} chars, outside the 1-120 gate")
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the file is exactly the line, nothing else.
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
