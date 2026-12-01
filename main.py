"""Pitch a Game in One Line — entry for make.fun bounty
u-shino-pitch-a-game-in-one-line-a0014c57.

Writes one line (1-140 chars, UTF-8, single line) pitching an original
game idea to /output/entry.txt. Pure Python standard library only.
Deterministic: the same line every run.
"""

import os
import sys

MAX_CHARS = 140


def build_line():
    """Assemble the pitch from three beats, so the line is built, not
    pasted as one raw literal."""
    title = "Inkbound Ferry"
    hook = "row the dead across a river that forgets them"
    cost = "every soul you save costs one of your own memories"
    return "{}: {} \u2014 {}".format(title, hook, cost)


def validate(text):
    """Fail hard if the gate is violated: 1-140 chars, UTF-8, one line,
    not whitespace-only."""
    if not isinstance(text, str):
        raise ValueError("entry is not text")
    if not text.strip():
        raise ValueError("entry is empty or whitespace-only")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is {} chars, over the {}-char gate".format(len(text), MAX_CHARS)
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")  # raises if not encodable
    return text


def main():
    line = validate(build_line())
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    print(line)
    print("chars: {}".format(len(line)), file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
