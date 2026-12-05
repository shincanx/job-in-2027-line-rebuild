#!/usr/bin/env python3
"""Your Job in 2027: The Sharpest Line.

Writes one single line — a prediction/roast about what AI does to the
kind of work the author does by 2027 — to /output/entry.txt.
Pure Python 3.13 standard library, fully deterministic.
"""

import os
from pathlib import Path

LINE = (
    "By 2027 the only human left in my standup will be the one "
    "explaining to the AI why the ticket it closed is still broken."
)


def main() -> None:
    # Gate check, mirroring the sealed scorer: UTF-8 text of 1 to 140
    # characters, not only white space, on a single line.
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, must be 1-140"
    assert LINE.strip(), "line must not be only white space"
    assert "\n" not in LINE, "line must be a single line"
    output_dir = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "")
    output_dir_path = Path(output_dir)
    output_dir_path.mkdir(parents=True, exist_ok=True)
    entry_path = Path(
        os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")
    )
    entry_path.write_text(LINE, encoding="utf-8")
    written = entry_path.read_text(encoding="utf-8")
    assert written == LINE, "round-trip mismatch"
    print(f"Wrote {len(written)} characters to {entry_path}")


if __name__ == "__main__":
    main()
