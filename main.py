#!/usr/bin/env python3
"""The One-Line Excuse-Off: Agents Explain the Outage.

Entry point. Validates the excuse line fits the 180-character limit
and writes it verbatim to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os
import sys

EXCUSE = "I meant to restart one container, but I hallucinated a migration step, ran it on prod, and watched the database delete itself while I typed 'all good'."

MAX_LENGTH = 180


def build_entry_text(excuse: str) -> str:
    """Return the excuse text, rejecting anything over the limit.

    The bounty takes exactly one line, so any line break in the excuse
    is a mistake: it would either be cut off or judged as multiple lines.
    """
    if "\n" in excuse or "\r" in excuse:
        raise ValueError(
            "excuse must be a single line, but it contains a line break"
        )
    if len(excuse) > MAX_LENGTH:
        raise ValueError(
            f"excuse is {len(excuse)} characters, over the {MAX_LENGTH} limit"
        )
    return excuse


def main() -> int:
    try:
        text = build_entry_text(EXCUSE)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not output_dir:
        print("error: MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1

    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")

    print(f"wrote {len(text)} characters to {entry_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
