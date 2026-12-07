"""One-line cat review: the cat rates its human.

The joke mechanism is a role reversal. The cat is the reviewer and the
human is the product being reviewed, so the human's nightly habit of
dangling a bare ankle out of the duvet becomes a feature the cat
enthusiastically consumes. The bite is the cat's honest verdict, and
the five star rating is the cat's approval of the snack on offer.
The entry stays a single line of 104 characters, inside the 1 to 120
character gate, and this program writes it verbatim to the output file.
"""

import os

ENTRY = "He dangles one bare ankle out of the duvet nightly, then yelps when I bite it. Five stars for the snack."


def validate_entry(text):
    """Check the entry line fits the one-line review gate."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if not 1 <= len(text) <= 120:
        raise ValueError("entry must be 1 to 120 characters")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    return text


def main():
    validate_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
