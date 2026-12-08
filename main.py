"""Write the fixed office joke to the competition artifact."""

import os
from pathlib import Path


SOURCE_PATH = Path(__file__).resolve().with_name("sentence.txt")
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    entry = SOURCE_PATH.read_text(encoding="utf-8")
    if not entry.strip() or not 1 <= len(entry) <= 280:
        raise ValueError("The office joke must contain 1 to 280 characters.")
    if len(entry.splitlines()) != 1 or "\n" in entry or "\r" in entry:
        raise ValueError("The office joke must occupy one line without a newline.")
    if not entry.isascii():
        raise ValueError("The office joke must contain ASCII characters only.")

    os.makedirs(OUTPUT_PATH.parent, exist_ok=True)
    OUTPUT_PATH.write_text(entry, encoding="utf-8")


if __name__ == "__main__":
    main()
