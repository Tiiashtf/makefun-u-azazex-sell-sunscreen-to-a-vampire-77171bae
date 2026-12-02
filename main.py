#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire — make.fun entry.

Writes the one line that gets a vampire to buy sunscreen to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The line: vampires are defined by dodging the sun, so the sharpest
twist is not surviving it but wanting what it gives everyone else —
a tan. "Everyone says vampires can't tan" states the old rule; two
weeks of SPF 50 breaks it, and the glow is the proof. Sunscreen and
vampire are both unmistakable, no coffin / mirror / garlic cliche,
and the line reads in a single breath.
"""

import os
import sys

LINE = (
    "Everyone says vampires can't tan. "
    "Two weeks of SPF 50 and I've got the glow to prove them wrong."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    # Create the output directory if the grader did not pre-create it.
    # Never delete it: the grader may run with a root-owned /output
    # inside a sticky parent, where removing it fails with EPERM.
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
