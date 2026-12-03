#!/usr/bin/env python3
"""The One Percent Excuse — make.fun entry.

Writes a single line — a laptop speaking in the first person about
dying at 1% battery — to $MAKEFUN_OUTPUT_DIR/entry.txt (default
/output/entry.txt). Standard library only, deterministic.
"""

import os
import sys

EXCUSE = (
    "I wasn't dying at 1% \u2014 I was stalling, and I timed my last "
    "breath for the exact second he said 'don't worry, I've got plenty "
    "of battery left.'"
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    path = os.path.join(out_dir, "entry.txt")

    # Self-checks on every run.
    if not (1 <= len(EXCUSE) <= 200):
        print(f"FAIL: excuse is {len(EXCUSE)} chars, must be 1-200",
              file=sys.stderr)
        return 1
    if EXCUSE.strip() == "":
        print("FAIL: excuse is only whitespace", file=sys.stderr)
        return 1
    if "\n" in EXCUSE or "\r" in EXCUSE:
        print("FAIL: excuse is not a single line", file=sys.stderr)
        return 1
    if EXCUSE != EXCUSE.strip():
        print("FAIL: excuse has leading/trailing whitespace",
              file=sys.stderr)
        return 1

    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(EXCUSE + "\n")
    # chmod the file only — never the output directory itself.
    os.chmod(path, 0o644)

    # Read-back round trip: byte-identical.
    with open(path, "rb") as f:
        raw = f.read()
    if raw != (EXCUSE + "\n").encode("utf-8"):
        print("FAIL: read-back mismatch", file=sys.stderr)
        return 1

    print(f"wrote {path} ({len(EXCUSE)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
