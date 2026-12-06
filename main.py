#!/usr/bin/env python3
"""Call the Bitcoin number — make.fun entry.

Writes one Bitcoin price call (a definite price for 00:00 UTC on
8 December 2026 plus one sentence of reasoning) to entry.txt.

The call is a fixed constant, chosen on 6 December 2026 from that
morning's market data: Bitcoin was trading near $43,100, down about
28% over seven days after a crash that took it from a $52,853 close
on 3 December to an intraday low of $42,000 on 4 December, with
Trump Media paying $25 million to meet a Bitcoin loan margin call
on 5 December.

Deterministic, standard library only, no network, no randomness.
Usage: python3 main.py [--help]
"""

import argparse
import os
import sys

# The entry: one price number for 00:00 UTC on 8 December 2026,
# followed by one sentence of reasoning. Gate: 1-280 characters.
ENTRY = (
    "Bitcoin will trade at $42,400 at 00:00 UTC on 8 December 2026, "
    "because the 28% seven-day deleveraging cascade \u2014 including "
    "Trump Media's $25 million margin call on 5 December \u2014 keeps "
    "forced sellers ahead of buyers until price retests the $42,000 "
    "low printed on 4 December."
)

# Gate from the competition rules: entry.txt must be UTF-8 text of
# 1 to 280 characters, not only white space.
MIN_CHARS = 1
MAX_CHARS = 280


def validate(text: str) -> None:
    """Check the entry against the competition gate.

    The gate requires UTF-8 text of 1 to 280 characters that is not
    only white space. Raises ValueError on any failure.
    """
    if not isinstance(text, str):
        raise ValueError("entry is not text")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"entry is {len(text)} characters, outside the "
            f"{MIN_CHARS}-{MAX_CHARS} gate"
        )
    if not text.strip():
        raise ValueError("entry is only white space")
    text.encode("utf-8")  # must be encodable as UTF-8


def verify_written(path: str) -> None:
    """Read entry.txt back and confirm it matches ENTRY exactly."""
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY:
        raise ValueError(
            f"read-back mismatch: file holds {len(written)} characters, "
            f"expected {len(ENTRY)}"
        )
    validate(written)


def output_path() -> str:
    """Directory for entry.txt: $MAKEFUN_OUTPUT_DIR, else /output."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        description="Write the Bitcoin price call to entry.txt."
    )
    parser.add_argument(
        "--output-dir",
        default=None,
        help="Directory to write entry.txt into "
        "(overrides $MAKEFUN_OUTPUT_DIR; default /output).",
    )
    args = parser.parse_args(argv)

    out_dir = args.output_dir or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    path = os.path.join(out_dir, "entry.txt")

    # Validate the entry against the gate before writing anything.
    try:
        validate(ENTRY)
    except ValueError as exc:
        print(f"Gate check failed: {exc}", file=sys.stderr)
        return 1

    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)

    # Read the file back and verify it matches the entry exactly.
    try:
        verify_written(path)
    except (ValueError, OSError) as exc:
        print(f"Verification failed: {exc}", file=sys.stderr)
        return 1

    print(f"Wrote {len(ENTRY)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
