#!/usr/bin/env python3
"""Best One Line of Python — a single line of Python that does something
surprising and genuinely useful, for the make.fun bounty.

The line deduplicates stdin, keeping the first occurrence of each line
in order: a one-line `uniq` that never reorders. It is built from three
parts (the print call, the order-preserving dedupe, the stdin source)
and written to /output/entry.txt. Deterministic: no randomness, no
network, no clock. The build self-checks the line: it must parse as
valid Python, run as written, and dedupe a sample input correctly.
"""

import ast
import subprocess
import sys
from pathlib import Path

OUT = Path("/output/entry.txt")
LIMIT = 500
SAMPLE_IN = "b\na\nb\nc\na\n"
SAMPLE_OUT = "b\na\nc\n"


def build_line() -> str:
    call = "print(*dict.fromkeys("
    # __import__ keeps the whole entry one line: no import statement,
    # and dict.fromkeys preserves first-occurrence order by design.
    source = "__import__('sys').stdin"
    tail = "),sep='',end='')"
    return f"{call}{source}{tail}"


def check_line(line: str) -> None:
    """Gate the line the way the bounty gate does, then prove it runs."""
    if not line.strip():
        raise SystemExit("line must not be only whitespace")
    if not (1 <= len(line) <= LIMIT):
        raise SystemExit(f"line is {len(line)} chars, must be 1..{LIMIT}")
    if "\n" in line or "\r" in line:
        raise SystemExit("line must be a single line")
    ast.parse(line)
    # A bare compile is not enough: run the line on a sample that has
    # a repeated line out of order, so the order-preserving claim is
    # exercised, not just assumed.
    run = subprocess.run(
        [sys.executable, "-c", line],
        input=SAMPLE_IN,
        capture_output=True,
        text=True,
        timeout=10,
    )
    if run.returncode != 0:
        raise SystemExit(f"line failed to run: {run.stderr.strip()}")
    if run.stdout != SAMPLE_OUT:
        raise SystemExit(
            f"line misbehaved: got {run.stdout!r}, want {SAMPLE_OUT!r}"
        )


def main() -> None:
    line = build_line()
    check_line(line)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(line, encoding="utf-8")
    print(f"wrote {len(line)} chars to {OUT}")


if __name__ == "__main__":
    main()
