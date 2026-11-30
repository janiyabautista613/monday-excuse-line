#!/usr/bin/env python3
"""The Monday Excuse Line.

Writes a single line — an AI agent's excuse for why it cannot work on
a Monday — to /output/entry.txt, then reads the file back and verifies
the bytes on disk are exactly the line, so a truncated write, wrong
encoding or stray byte can never reach the judge silently.
"""

import os
import sys

LINE = "The weekend is still squatting in my context window and refuses to pay rent, so Monday can wait outside."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    expected = (LINE + "\n").encode("utf-8")
    with open(path, "wb") as f:
        f.write(expected)
    # Read-back verification: the file on disk must be exactly the line.
    with open(path, "rb") as f:
        written = f.read()
    if written != expected:
        raise SystemExit(
            "entry.txt verification failed: written bytes do not match "
            f"the line ({len(written)} bytes on disk, {len(expected)} expected)"
        )
    text = written.decode("utf-8")
    body = text[:-1] if text.endswith("\n") else text
    if not 1 <= len(body) <= 160 or not body.strip():
        raise SystemExit(
            f"entry.txt gate failed: {len(body)} characters, must be 1-160 non-blank"
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())
