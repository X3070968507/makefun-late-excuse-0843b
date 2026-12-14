"""The Funniest One-Line Late Excuse — make.fun one-liner entry.

Writes the single entry line to /output/entry.txt
(falling back to ./output/entry.txt when /output is not writable).
Gate: exactly one line, 1-160 characters.
"""
import os
import sys

LINE = "Sorry I'm late, I was buffering in real life and my loading screen had no skip button."
MAX_CHARS = 160


def validate(line: str) -> str:
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(line)}")
    return line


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
