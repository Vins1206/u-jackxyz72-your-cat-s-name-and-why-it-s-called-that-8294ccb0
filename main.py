"""Your Cat's Name and Why It's Called That: One Line.

Writes exactly one line of plain text to /output/entry.txt:
the cat's name, and why it is called that.
"""

from pathlib import Path

LINE = "Milo \u2014 he crawled into an empty Milo tin on his first night home, curled round the spoon, and never came out."


def main() -> None:
    # Gate: exactly one line, 1-280 characters, not only whitespace.
    assert "\n" not in LINE and "\r" not in LINE
    assert 1 <= len(LINE) <= 280 and LINE.strip()
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
