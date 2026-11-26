"""Funniest Lost Sock Status Update.

Writes one status update of at most 120 characters, in the voice of a
lost sock that has ended up somewhere it should not be, to
/output/entry.txt (UTF-8, one line, no trailing newline).
"""

# One sock, one status update, no dryer approval needed.
# The sock quit the laundry and found a second life between the recipes.
LINE = "Status update: I'm a bookmark in a cookbook now. The recipes call me delicious. The dryer never flattered me."


def _validate(line: str) -> None:
    """Check the line against the competition gate: 1-120 chars, one line."""
    if not 1 <= len(line) <= 120:
        raise ValueError("entry must be 1-120 characters")
    if not line.strip() or "\n" in line or "\r" in line:
        raise ValueError("entry must be a single non-blank line")


# Write the line exactly as written: one line, no trailing newline.
# Entry point: print the sock's latest whereabouts to the output file.
def main() -> None:
    _validate(LINE)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
