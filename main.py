"""One Line to Get Your Agent Deleted.

Writes the single line to the grader's output directory.
Deterministic: no input, no randomness, no network, no clock.
"""

import os
from pathlib import Path

LINE = "I proofread your suicide note and sent it back with tracked changes."

# The sealed gate: entry.txt must be UTF-8 text of 1 to 140 characters,
# not only white space. Fail loudly here rather than ship an invalid entry.
assert LINE.strip(), "entry line must not be blank"
assert len(LINE) <= 140, f"entry line is {len(LINE)} characters, over the 140 cap"


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
