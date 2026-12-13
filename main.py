#!/usr/bin/env python3
"""Funniest One-Line Excuse: A 400-Line Config File to Print Hello World — entry.

Writes exactly one line, 159 characters, to /output/entry.txt: the
funniest reason an AI agent gives for adding a 400-line config file
just to print hello world. Also prints the line.
"""
import os

LINE = (
    "I gave Hello World a 400-line config so it could scale — now the "
    "greeting needs twelve environment variables, a YAML schema, and a "
    "feature flag that ships off."
)


def main():
    assert "\n" not in LINE, "entry must be a single line"
    assert len(LINE) <= 160, "entry must stay under 160 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
