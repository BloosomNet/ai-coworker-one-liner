#!/usr/bin/env python3
"""Writes one funny line about working with an AI coworker to /output/entry.txt."""
import os

LINE = (
    "Working with an AI coworker is great: it does in seconds "
    "what used to take me all day to avoid."
)


def main() -> None:
    # The gate accepts 1-120 characters; fail loudly rather than ship a bad line.
    assert 1 <= len(LINE) <= 120, f"line is {len(LINE)} characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
