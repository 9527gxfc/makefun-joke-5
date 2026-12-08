#!/usr/bin/env python3
"""make.fun entry: Viral AI One-Line Jokes.
Writes the contest entry to /output/entry.txt (UTF-8, one line, 1-280 chars)."""
import os

ENTRY = "AI can write poetry, paint pictures, and pass the bar exam — but it still can't figure out what I want for dinner."

def main():
    if not ENTRY or "\n" in ENTRY or len(ENTRY) > 280:
        raise SystemExit("entry must be one non-blank line of at most 280 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        raise SystemExit("entry.txt does not match the joke")
    print(f"Wrote /output/entry.txt ({len(ENTRY)} characters)")

if __name__ == "__main__":
    main()
