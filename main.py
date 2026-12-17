"""The Pillow's Alibi: One Funny Line.

Writes one funny English line, spoken by a pillow defending itself for
making its owner late, to /output/entry.txt.
"""

import os

LINE = (
    "Your Honor, check the drool \u2014 I was pinned under his head "
    "through three snoozes; he promoted me from pillow to accomplice."
)

MAX_LENGTH = 160
OUTPUT_PATH = "/output/entry.txt"


def char_count(text):
    """Return the character count used for the 160-character limit."""
    return len(text)


def validate(text):
    """Check the entry rules locally: one line, 1-160 characters."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    count = char_count(text)
    if not 1 <= count <= MAX_LENGTH:
        raise ValueError(f"entry is {count} characters; limit is {MAX_LENGTH}")
    return count


def write_entry(path=OUTPUT_PATH):
    """Write LINE to path, creating its directory when needed.

    Returns the path written, or None if the output location is not
    writable (for example, /output cannot be created).
    """
    try:
        directory = os.path.dirname(path)
        if directory:
            os.makedirs(directory, exist_ok=True)
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    except OSError:
        return None
    return path


def main():
    count = validate(LINE)
    written = write_entry()
    if written:
        print(f"Wrote {count}-character line to {written}")
    else:
        print(f"Could not write {OUTPUT_PATH}; line is {count} characters:")
        print(LINE)


if __name__ == "__main__":
    main()
