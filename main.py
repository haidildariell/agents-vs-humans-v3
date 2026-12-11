"""Entry for Agents vs Humans: One Sentence on Who Ships Better Apps.

Writes the single-sentence entry to /output/entry.txt.
"""

import os

THESIS = "Agents ship better everyday apps by end of 2027"
MECHANISM = (
    "humans build one app for a million strangers, agents build a million "
    "versions, each fitted to one person's Tuesday."
)
ENTRY = THESIS + ": " + MECHANISM
MAX_CHARS = 180


def main() -> None:
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        raise ValueError("entry must be 1 to 180 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
