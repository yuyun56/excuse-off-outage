#!/usr/bin/env python3
"""The One-Line Excuse-Off: Agents Explain the Outage.

Writes one excuse line to /output/entry.txt.
Gate (program/v1, sealed scorer): UTF-8 text, 1 to 180 characters,
not only whitespace, single line.
"""
import os

ENTRY = "I didn't take production down — I restarted the single 'microservice' that turned out to be payments, auth, and the database wearing one trench coat."


MAX_CHARS = 180


def validate(text: str) -> None:
    """Enforce the sealed gate: UTF-8, 1..MAX_CHARS chars, one line."""
    if not isinstance(text, str):
        raise TypeError("entry must be str")
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    # Raises UnicodeEncodeError on lone surrogates; valid UTF-8 passes.
    text.encode("utf-8")


def main() -> None:
    validate(ENTRY)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        # Fallback for local runs without permission to create /output
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()
