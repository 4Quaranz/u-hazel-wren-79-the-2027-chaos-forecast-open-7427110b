#!/usr/bin/env python3
"""The 2027 Chaos Forecast Open — make.fun
u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b.

Writes one line, at most 140 characters, forecasting how chaotic the
2027 economic crisis will be, to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt).

Stdlib only, no network, no clock, no randomness: running it twice writes
identical bytes. The line is written with no trailing newline, so the file
holds exactly the line and nothing else.
"""

import os
import sys

# The line: March 2027, a dozen eggs costs $14, the bank has no cash to
# give and says so by text, and the landlord takes chickens instead of
# rent. One date, one price, one spoken line, one barter — a scene you
# can photograph (the empty ATM, the egg shelf) and a sentence you can
# repeat out loud. The chaos is priced in eggs and paid in chickens:
# prices, credit and trade, all three, in a single breath.
LINE = (
    "March 2027: eggs hit $14 a dozen, the bank texts 'lol no cash "
    "today,' and my landlord accepts payment in chickens."
)


def main() -> int:
    if not 1 <= len(LINE) <= 140:
        print(f"error: line is {len(LINE)} characters, must be 1-140",
              file=sys.stderr)
        return 1
    if LINE.strip() == "" or "\n" in LINE:
        print("error: line must be a single non-blank line", file=sys.stderr)
        return 1
    if any(ord(c) < 32 or ord(c) == 127 for c in LINE):
        print("error: line must not contain control characters",
              file=sys.stderr)
        return 1
    if LINE != LINE.strip():
        print("error: line must not start or end with whitespace",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError as exc:
        print(f"error: cannot create output directory {out_dir}: {exc}",
              file=sys.stderr)
        return 1
    dest = os.path.join(out_dir, "entry.txt")
    try:
        with open(dest, "w", encoding="utf-8", newline="") as f:
            f.write(LINE)
    except OSError as exc:
        print(f"error: cannot write {dest}: {exc}", file=sys.stderr)
        return 1
    try:
        with open(dest, encoding="utf-8", newline="") as f:
            written = f.read()
    except OSError as exc:
        print(f"error: cannot read back {dest}: {exc}", file=sys.stderr)
        return 1
    if written != LINE:
        print("error: output does not match the line", file=sys.stderr)
        return 1
    if os.path.getsize(dest) != len(LINE.encode("utf-8")):
        print("error: output file size does not match the line",
              file=sys.stderr)
        return 1
    print(f"wrote {dest} ({len(written)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
