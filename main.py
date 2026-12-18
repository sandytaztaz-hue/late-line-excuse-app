"""LateLine entry writer.

Writes the one-line entry text to /output/entry.txt.
Standard library only, no network access.
"""

from pathlib import Path

ENTRY_TEXT = (
    "LateLine turns a panicked commute into a boss-ready excuse in one tap, "
    "before you reach the office door. Pick traffic, weather, pets or "
    "plumbing; add your street, your boss's name and minutes lost; then "
    "copy, send and walk in calm. Sample: 'Sorry, Pak Dedi, a goat by the "
    "toll gate headbutted my scooter, chewed my helmet strap and held 23 "
    "minutes of traffic hostage.' Download LateLine: arrive late, never "
    "speechless."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
