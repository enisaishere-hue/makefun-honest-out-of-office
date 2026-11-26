#!/usr/bin/env python3
"""The Painfully Honest Out-of-Office -- make.fun entry.

An out-of-office reply that tells the truth: away until Monday, and
out of enthusiasm until further notice. No "I will respond promptly",
no fake urgency -- just the honest version.

No fake urgency and no promise to reply promptly: the joke is that the reply is the truth.

Writes the reply to entry.txt in the output directory, taken from
MAKEFUN_OUTPUT_DIR (default /output) or from the first argument.
"""

import os
import sys


def reply():
    return ("I'm out of office until Monday, "
            "and out of enthusiasm until further notice.")


def main(argv):
    text = reply()
    # This bounty gates entry.txt at 1-200 characters.
    if not 1 <= len(text) <= 200:
        print("out-of-office must be 1-200 characters, got %d" % len(text),
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if len(argv) > 1:
        out_dir = argv[1]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"),
              "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
