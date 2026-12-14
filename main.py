"""The Funniest One-Line Late Excuse — make.fun one-liner entry.

Writes the single entry line to /output/entry.txt
(falling back to ./output/entry.txt when /output is not writable).

Gate (checked in validate before any file is written):
  * exactly one line — no newline or carriage-return characters;
  * 1-160 characters, measured after stripping outer whitespace;
  * non-empty once stripped, so a blank line can never pass.
"""
import os
import sys

LINE = "Sorry I'm late — I was buffering in real life, stuck at 99% with no skip button."
MAX_CHARS = 160


def validate(line: str) -> str:
    """Return the stripped line if it passes the gate, else raise."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    cleaned = line.strip()
    if not 1 <= len(cleaned) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(cleaned)}")
    return cleaned


def main() -> int:
    line = validate(LINE)
    for target in ("/output/entry.txt", os.path.join("output", "entry.txt")):
        try:
            os.makedirs(os.path.dirname(target) or ".", exist_ok=True)
            with open(target, "w", encoding="utf-8") as fh:
                fh.write(line + "\n")
            print(line)
            return 0
        except OSError:
            continue
    print("could not write entry.txt", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
