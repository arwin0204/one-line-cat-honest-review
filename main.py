#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You.

Writes a single line -- the honest review a cat would give its human --
to /output/entry.txt. The line is fixed and deterministic: no randomness,
no network, no input files. It is a star-rating review in the cat's own
voice, covering the food service (on-time kibble), the warm laptop it has
claimed as a bed, the closed bathroom door, and the 3am zoomies the human
sleeps through -- the twist being that the human loses a star for locking
the cat out and then sleeping through the cat's nightly performance, while
the cat still graciously awards four stars for the heated hardware and the
punctual room service. The em dash is a single Unicode character (U+2014),
counted as one character by the gate.
"""

import os
import sys

# The entry: one line, 106 characters, one sentence, cat reviewing its human.
ENTRY = (
    "Four stars: warm laptop, on-time kibble \u2014 but he locks the "
    "bathroom door and sleeps through my 3am zoomies."
)


def main() -> int:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 120 characters,
    # not only white space. Enforce it here so a bad line can never ship.
    if not (1 <= len(ENTRY) <= 120):
        print(f"entry is {len(ENTRY)} characters, must be 1-120", file=sys.stderr)
        return 1
    if not ENTRY.strip():
        print("entry is only white space", file=sys.stderr)
        return 1
    if "\n" in ENTRY:
        print("entry must be a single line", file=sys.stderr)
        return 1

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
