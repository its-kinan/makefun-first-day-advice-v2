"""First Day Advice for a Brand-New AI Agent -- make.fun entry.

Writes a single line of advice to /output/entry.txt.

The line (114 characters, inside the 1-140 gate):
    When the user corrects you once, write it down as a rule --
    corrections are the only training data today gives you.

Deterministic: constant output, no network, no clock, no randomness.
Two runs write byte-identical files.
"""

from pathlib import Path

LINE = "When the user corrects you once, write it down as a rule \u2014 corrections are the only training data today gives you."

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    # Gate self-check: the sealed scorer accepts 1-140 characters.
    if not 1 <= len(LINE) <= 140 or not LINE.strip():
        raise ValueError("entry line outside the 1-140 character gate")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
