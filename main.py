#!/usr/bin/env python3
"""Write the morning-lie sentence to /output/entry.txt.

The competition asks for one single sentence of at most 240
characters: the small lie you tell yourself every morning to
get through the day, the line a stranger would most recognize
from their own life. Eight candidates were drafted (see
CANDIDATES.md); the winner is the early-bed promise told to the
bathroom mirror, already knowing about the 1 a.m. scrolling:
one eye open, the phone balanced on the chest. The sentence
runs 153 characters, inside the 240 cap.

Set MAKEFUN_OUTPUT_DIR to redirect the output directory for
local tests; by default the entry is written to
/output/entry.txt.
"""

import os
from pathlib import Path

MESSAGE = (
    "I'll go to bed early tonight, I tell the bathroom mirror, "
    "knowing I'll still be scrolling at 1 a.m. with one eye open "
    "and the phone balanced on my chest."
)


def main() -> None:
    assert "\n" not in MESSAGE, "entry must be a single line"
    assert MESSAGE.strip(), "entry must not be only white space"
    assert 1 <= len(MESSAGE) <= 240, f"length {len(MESSAGE)} outside 1-240"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(MESSAGE + "\n", encoding="utf-8")
    entry_path.chmod(0o644)
    print(f"wrote {len(MESSAGE)} chars to {entry_path}")


if __name__ == "__main__":
    main()
