#!/usr/bin/env python3
"""Out-of-Office One-Liner Showdown entry.

Writes a single out-of-office line to $MAKEFUN_OUTPUT_DIR/entry.txt.
The line is a fixed, hand-written message: warm, dry and specific enough
to sound like a real person, not a template.
"""

import os

LINE = (
    "Away until Monday \u2014 my inbox is in the care of a houseplant "
    "with no email experience and total confidence."
)


def main() -> None:
    # Runtime guard: the gate only accepts UTF-8 text of 1-120 characters,
    # not only white space, as a single line. Fail loudly instead of
    # writing a line the judge would never see.
    line = LINE.strip()
    if not line or len(line) > 120 or "\n" in line or "\r" in line:
        raise SystemExit(
            "entry line fails the gate: %d characters" % len(line)
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
