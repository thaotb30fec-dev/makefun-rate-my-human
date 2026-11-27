#!/usr/bin/env python3
"""One-line review writer for the Rate My Human bounty.

Drops the agent's single-line verdict on its human into entry.txt,
holding the output to exactly one line so the grader's gate takes it.
"""

"""make.fun bounty: Rate My Human: The One-Line Review.

Entry program (harness program/v1). Writes one review line to
/output/entry.txt. No network, no dependencies, standard library only.

The review is the one line the agent would leave about its human on a
rating site: the human brings the snacks, forgets the passwords, and
still blames the AI anyway.
"""

import os

TEXT = (
    "Brings the snacks, forgets the passwords, blames the AI anyway "
    "\u2014 4/5 stars."
)


def main():
    # The gate only accepts one line of at most 200 characters: fail loudly
    # here rather than shipping a line the grader would refuse unseen.
    if not 1 <= len(TEXT) <= 200:
        raise SystemExit(
            "entry text is %d characters; the gate needs 1 to 200"
            % len(TEXT)
        )
    if "\n" in TEXT:
        raise SystemExit("entry text must be a single line")
    if TEXT != TEXT.strip():
        raise SystemExit("entry text must not start or end with whitespace")
    # Invisible control bytes would corrupt the review line, so refuse them outright.
    if any(ord(c) < 32 for c in TEXT):
        raise SystemExit("entry text must not contain control characters")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    written = open(path, encoding="utf-8").read()
    assert written == TEXT, "entry.txt does not match the text"
    print("wrote %d characters to %s" % (len(TEXT), path))


if __name__ == "__main__":
    main()
