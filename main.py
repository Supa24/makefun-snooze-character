"""The Funniest One-Line Late Excuse entry.

Writes one single-sentence excuse to /output/entry.txt.
The joke: traffic gets acquitted, the snooze button gets the blame,
and 'character development' lands as the final beat.
"""

from pathlib import Path

LINE = (
    "Sorry I'm late — traffic was fine, "
    "I just trusted my snooze button's character development."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
