"""Hydration reminder, then an email to mom: one AI-assistant line.

entry.txt carries the joke. This program prints it unchanged and,
when MAKEFUN_OUTPUT_DIR points at the grader's folder, copies the
very same bytes there so judging sees the committed line.
"""

import os
import sys
from pathlib import Path

# Bounty gate: one original line, 140 characters maximum.
ASSISTANT_CAP = 140
ASSISTANT_FILE = "entry.txt"


def assistant_bytes() -> bytes:
    """Pull the committed line from beside this script."""
    script_dir = Path(__file__).resolve().parent
    return (script_dir / ASSISTANT_FILE).read_bytes()


def assistant_checked(raw_bytes: bytes) -> str:
    """Refuse an empty line or one longer than the gate allows."""
    joke_line = raw_bytes.decode("utf-8")
    if joke_line.strip() == "":
        raise ValueError("assistant line file is empty")
    if len(joke_line) > ASSISTANT_CAP:
        raise ValueError(f"assistant line runs {len(joke_line)} chars")
    return joke_line


def assistant_deliver(raw_bytes: bytes) -> None:
    """Place an exact copy in MAKEFUN_OUTPUT_DIR when it is set."""
    judge_folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if judge_folder:
        landing_spot = Path(judge_folder) / ASSISTANT_FILE
        landing_spot.parent.mkdir(parents=True, exist_ok=True)
        landing_spot.write_bytes(raw_bytes)


def assistant_main() -> int:
    """Check, deliver, and display the assistant joke."""
    payload = assistant_bytes()
    joke_line = assistant_checked(payload)
    assistant_deliver(payload)
    # Single terminal newline; the judged bytes remain untouched.
    sys.stdout.write(joke_line.rstrip("\n") + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(assistant_main())
