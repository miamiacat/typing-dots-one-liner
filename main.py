"""Typing Dots, Then Nothing: The One-Liner Contest entry.

Joke mechanics:
- Grounded detail: "By the door with one shoe on" freezes the narrator mid-departure,
  making the stakes concrete without stating them.
- Moment & twist: "the dots blink out" captures the typing indicator appearing and
  vanishing; "typed 'I'd love to' before checking if they actually would" uses a
  garden-path turn (subverting "before checking their calendar") to explain both why
  typing started and why it stopped.
"""

from __future__ import annotations

import os
from pathlib import Path

ENTRY = (
    'By the door with one shoe on, I watched the dots blink out. '
    'They typed "I\'d love to" before checking if they actually would.'
)


def validate_entry(text: str) -> None:
    """Validate single-line contest constraints (length, no newlines/edge spaces, ASCII only)."""
    assert 1 <= len(text) <= 140, f"Entry length {len(text)} out of range (1-140)"
    assert "\n" not in text and "\r" not in text, "Entry must not contain newlines"
    assert text == text.strip(), "Entry must not have leading or trailing whitespace"
    assert text.isascii(), "Entry must contain ASCII characters only"
    assert all(32 <= ord(ch) <= 126 for ch in text), "Entry must contain printable ASCII only"


def output_path() -> Path:
    """Return the target entry.txt path from MAKEFUN_OUTPUT_DIR (default /output)."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    return output_dir / "entry.txt"


def main() -> None:
    validate_entry(ENTRY)
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
