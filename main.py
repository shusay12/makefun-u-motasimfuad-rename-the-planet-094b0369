"""Rename the Planet — make.fun entry (u-motasimfuad-rename-the-planet-094b0369).

Writes one funny new name for a planet in our solar system, plus the why,
as a single line to /output/entry.txt.

The chosen line renames Earth "Group Project": Earth is the only planet
with life on it, so the joke leans on a trait no other planet has — billions
of species doing the work while one of them takes all the credit. The laugh
comes from the idea, not from a pun on the planet's name, and the punchline
lands on the last words.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

# The entry: one line, 1-200 characters, single line, no trailing newline.
ENTRY_LINE = (
    "Earth is now 'Group Project' \u2014 the only planet where billions of "
    "species do the work and one of them takes all the credit."
)

# Character count of ENTRY_LINE, checked on every run so a stray edit to
# the line fails loudly instead of silently changing the submission.
EXPECTED_CHARS = 122


def check_line(line: str) -> None:
    """Enforce the competition gate before writing anything."""
    if not line or not line.strip():
        raise ValueError("entry line must not be empty or whitespace-only")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    if line != line.strip():
        raise ValueError("entry line must not start or end with whitespace")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry line is {len(line)} characters, must be 1-200")
    if len(line) != EXPECTED_CHARS:
        raise ValueError(
            f"entry line is {len(line)} characters, expected {EXPECTED_CHARS}"
        )


def main() -> None:
    check_line(ENTRY_LINE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY_LINE, encoding="utf-8", newline="")
    print(f"wrote {len(ENTRY_LINE)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
