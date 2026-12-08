"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold prediction for crypto and AI in 2027 to
$MAKEFUN_OUTPUT_DIR/entry.txt (falling back to /output/entry.txt).
"""

import os

LINE = (
    "By March 2027, the first AI agent will earn $1 million in a month "
    "selling compute it rented, resold and repriced \u2014 without its "
    "owner ever logging in."
)


def main() -> None:
    # Gate: entry.txt must be 1-200 characters, a single line.
    line = LINE.strip()
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 200, f"entry is {len(line)} chars, must be 1-200"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
