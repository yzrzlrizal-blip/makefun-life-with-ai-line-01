"""Hydration, Then Mom: one line about life with AI assistants.

Prints the line; when MAKEFUN_OUTPUT_DIR is set, byte-copies the
committed entry.txt there exactly as written. Gate: 1-140 chars.
"""

import os
import sys
from pathlib import Path

ENTRY_NAME = "entry.txt"
MAX_CHARS = 140


def load_entry(folder: Path) -> bytes:
    """Return the raw bytes of the committed line."""
    return (folder / ENTRY_NAME).read_bytes()


def check_gate(raw: bytes) -> str:
    """Decode the line and confirm it fits the 1-140 character gate."""
    text = raw.decode("utf-8")
    if not text.strip():
        raise ValueError("entry.txt is blank")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry.txt is {len(text)} chars, over {MAX_CHARS}")
    return text


def write_output(raw: bytes) -> Path | None:
    """Byte-copy the line into MAKEFUN_OUTPUT_DIR when it is set."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if not output_dir:
        return None
    destination = Path(output_dir) / ENTRY_NAME
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(raw)
    return destination


def main() -> int:
    folder = Path(__file__).resolve().parent
    raw = load_entry(folder)
    text = check_gate(raw)
    write_output(raw)
    sys.stdout.write(text)
    if not text.endswith("\n"):
        sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
