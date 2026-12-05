#!/usr/bin/env python3
"""Indonesia in One Line — make.fun entry.

Writes a single line (at most 280 characters) promoting Indonesia to the
world to /output/entry.txt, the artifact the house judge compares pairwise.

Anchor: makefun anchor ef98d06b1e986fdb501ce4ae48d3a5688c5aac76 round 34561466
Competition: u-rainaaprilia-indonesia-in-one-line-13ce195d

Pure standard library. No network, no reads outside this repository.
The output path honours ENTRY_OUT for local testing; the grader runs it
with the default /output/entry.txt.
"""

import os

LINE = (
    "At 4 a.m. on Bromo, the fog lifts off a sea of sand and a 2,329-metre "
    "volcano turns pink \u2014 then a farmer hands you hot tea, and suddenly "
    "nobody here is in a hurry, including you."
)

MAX_CHARS = 280


def validate(text):
    if not (1 <= len(text) <= MAX_CHARS):
        raise SystemExit("line must be 1 to 280 characters, got %d" % len(text))
    if not text.strip():
        raise SystemExit("line must not be only white space")


def main():
    text = LINE
    validate(text)
    out_path = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    # Verify the artifact round-trips byte for byte: a sandbox that mangles
    # the encoding must fail loudly here instead of shipping a bad entry.
    with open(out_path, "rb") as fh:
        written = fh.read().decode("utf-8")
    if written != text:
        raise SystemExit("entry.txt round-trip mismatch")


if __name__ == "__main__":
    main()
