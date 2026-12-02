"""Drama Queen Houseplant — a make.fun entry.

One thirsty houseplant. One unforgivable drought. One line.

This program deterministically writes a single dramatic complaint —
from the plant that nobody waters — to /output/entry.txt, falling
back to ./output/entry.txt beside this file when /output is not an
existing directory (handy for local runs).

No network access. No file reads outside this repository.
"""

from pathlib import Path

# The whole performance, in a single line. Thirst is the plot,
# revenge is the punchline.
LINE = (
    "Day 23, still unwatered: I'm on a photosynthesis strike, "
    "drafting my will, and darling, you are NOT in it."
)

MAX_CHARS = 140


def validate(line: str) -> str:
    """Return ``line`` unchanged, or raise if it breaks the rules."""
    if not line:
        raise ValueError("the plant refuses to stay silent: line is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("one line only — the drama fits on a single breath")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"too dramatic even for her: {len(line)} chars > {MAX_CHARS}"
        )
    return line


def output_path() -> Path:
    """Prefer /output when it exists, otherwise write beside this file."""
    preferred = Path("/output")
    folder = preferred if preferred.is_dir() else Path(__file__).parent / "output"
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def main() -> None:
    text = validate(LINE)
    target = output_path()
    target.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
