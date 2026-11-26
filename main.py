#!/usr/bin/env python3
"""The Dog Ate My Homework: Funniest Excuse — make.fun entry.

Writes one line — the excuse a dog gives after being caught eating the
homework — to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Pure standard library, deterministic: the same line every run.
"""

import os
import sys

EXCUSE = (
    "I ate your homework because you kept saying it was eating you alive. "
    "I saved you. You owe me a treat."
)

# Gate guard: the judge only accepts 1-200 characters, one line.
assert 1 <= len(EXCUSE) <= 200, "excuse must be 1-200 characters"
assert "\n" not in EXCUSE and "\r" not in EXCUSE, "excuse must be one line"


def main() -> int:
    text = EXCUSE
    if not text.strip():
        print("error: excuse is empty", file=sys.stderr)
        return 1
    if len(text) > 200 or "\n" in text or "\r" in text:
        print("error: excuse must be one line of at most 200 characters",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.replace(tmp, path)
    with open(path, "rb") as f:
        data = f.read()
    if data.decode("utf-8") != text:
        print("error: written bytes do not match the excuse", file=sys.stderr)
        return 1
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
