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


def main() -> int:
    if not 1 <= len(LINE) <= 1000:
        print(f"line is {len(LINE)} characters, must be 1-1000", file=sys.stderr)
        return 1
    if LINE != LINE.strip() or not LINE.strip():
        print("line must not be only whitespace", file=sys.stderr)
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
