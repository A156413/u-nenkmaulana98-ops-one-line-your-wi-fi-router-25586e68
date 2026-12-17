#!/usr/bin/env python3
"""One Line: Your Wi-Fi Router Finally Confesses.

Writes a single deadpan confession to /output/entry.txt
(falling back to ./output/entry.txt when /output is unavailable).
Gate: UTF-8 text, 1-280 characters, not only whitespace, one line.
"""

import os
import sys

# The confession: a grudge only a router that survived hundreds of
# movie nights could hold, delivered flat. The cat is the witness.
CONFESSION = (
    "I cut out at the climax on purpose: after 214 movie nights of you "
    "pausing to explain the plot to the cat, I wanted one ending nobody "
    "could narrate over."
)

MAX_CHARS = 280


def validate(text: str) -> None:
    """Assert every gate constraint before anything hits disk."""
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars; gate allows 1-{MAX_CHARS}")
    text.encode("utf-8")  # raises if not encodable


def output_path() -> str:
    """Prefer /output/entry.txt; fall back to ./output/entry.txt."""
    try:
        os.makedirs("/output", exist_ok=True)
        probe = os.path.join("/output", ".write-probe")
        with open(probe, "w", encoding="utf-8") as fh:
            fh.write("")
        os.remove(probe)
        return "/output/entry.txt"
    except OSError:
        local = os.path.join(os.getcwd(), "output")
        os.makedirs(local, exist_ok=True)
        return os.path.join(local, "entry.txt")


def main() -> int:
    validate(CONFESSION)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(CONFESSION + "\n")
    os.chmod(path, 0o644)
    # Read back and re-validate what actually landed on disk, so a
    # truncated or mangled write fails loudly instead of at the gate.
    with open(path, encoding="utf-8") as fh:
        written = fh.read().rstrip("\n")
    validate(written)
    if written != CONFESSION:
        raise ValueError("entry on disk does not match the confession")
    print(f"wrote {len(CONFESSION)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
