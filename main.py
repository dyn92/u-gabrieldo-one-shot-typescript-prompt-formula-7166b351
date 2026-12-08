#!/usr/bin/env python3
"""One-Shot TypeScript Prompt Formula — make.fun entry.

Writes one prompt formula (at most 1000 characters) to
/output/entry.txt: the reusable text a developer hands an AI coding
agent to ship a clean, zero-bug TypeScript app in a single pass.

Pure Python standard library only; no third-party packages, no network.
"""

import os
import sys

LINE = (
    "You are a senior TypeScript engineer shipping [APP] with [STACK]. "
    "Rules, non-negotiable: strict mode on; no any, no @ts-ignore, no "
    "non-null assertions without a comment proving safety; every failure "
    "path returns a typed Result or throws a named error — never a silent "
    "catch. Build in this order: types first, then pure logic with unit "
    "tests, then I/O at the edges. Before you call it shipped, run "
    "tsc --noEmit, eslint and the full test suite yourself, paste the real "
    "output of each, and list every assumption you made. If a check fails, "
    "fix the cause, never the check. Swap [APP]/[STACK] and reuse as-is."
)

OUTPUT_PATH = "/output/entry.txt"


MAX_CHARS = 1000


def validate(line: str) -> str | None:
    """Return an error message when the formula breaks the gate, else None."""
    if not 1 <= len(line) <= MAX_CHARS:
        return f"line is {len(line)} characters, must be 1-{MAX_CHARS}"
    if line != line.strip() or not line.strip():
        return "line must not be only whitespace"
    if "\n" in line or "\r" in line:
        return "line must be a single line"
    for placeholder in ("[APP]", "[STACK]"):
        if placeholder not in line:
            return f"formula must stay reusable: missing {placeholder}"
    return None


def main() -> int:
    error = validate(LINE)
    if error is not None:
        print(error, file=sys.stderr)
        return 1

    directory = os.path.dirname(OUTPUT_PATH)
    os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(LINE)

    print(f"Wrote {len(LINE)} characters to {OUTPUT_PATH}:")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
