"""Drama Queen Houseplant — a make.fun entry.

Writes the single most dramatic line a houseplant nobody has watered
could say, to /output/entry.txt (or ./output/entry.txt next to this
file when /output does not exist as a directory, e.g. local testing).

No network access. No file reads outside this repository.
"""

import os

LINE = "Day 23 without water. I have stopped making oxygen and started making a will, and you are not in it."


def main() -> None:
    out_dir = "/output"
    if not os.path.isdir(out_dir):
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
