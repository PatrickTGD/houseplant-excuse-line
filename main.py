"""Write the houseplant's one-sentence excuse to /output/entry.txt."""

import os

LINE = (
    "I did not die of thirst, I died of embarrassment after your "
    "neighbor watered me with your leftover holiday eggnog and "
    "called it 'plant protein'."
)
LIMIT = 200
OUTPUT_PATH = os.path.join(
    os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")


def validate_line(text, limit):
    """One clean sentence, inside the gate, no links or handles."""
    assert 1 <= len(text) <= limit, "line outside the character gate"
    assert text.endswith("."), "the excuse must end as a sentence"
    assert text.count(".") == 1, "exactly one sentence is allowed"
    assert "http" not in text and "@" not in text, "no links or names"
    assert "eggnog" in text, "keep the specific, petty detail"
    return text


def main():
    sentence = validate_line(LINE, LIMIT)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(sentence + "\n")


if __name__ == "__main__":
    main()
