"""Entry for make.fun: One Bowl, Five Minutes: Best High-Protein Snack."""

from pathlib import Path

TEXT = (
    "Whisk Greek yogurt, peanut butter, honey, cinnamon; fold in cottage "
    "cheese and berries; top with granola and peanuts — cheesecake in a "
    "bowl, 35g protein, four minutes, no cooking."
)


MAX_CHARS = 180  # this bounty's /output/entry.txt character gate


def main() -> None:
    # Guard the one-line contract before writing the entry.
    assert "\n" not in TEXT, "entry must be a single line"
    assert 0 < len(TEXT) <= MAX_CHARS, f"entry is {len(TEXT)} chars, limit {MAX_CHARS}"
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
