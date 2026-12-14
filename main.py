"""Write the one-line excuse for being late to /output/entry.txt.

Grandma called to ask if I'd eaten. Some questions you do not hang up on.
"""

from pathlib import Path

LINE = "Running 10 late — my grandma called to ask if I'd eaten, and hanging up on that is illegal in our family."


def main() -> None:
    assert 1 <= len(LINE) <= 140
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
