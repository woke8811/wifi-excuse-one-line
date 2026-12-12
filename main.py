"""Write a one-line Wi-Fi excuse to the entry output file."""

import os

LINE = (
    "I didn't drop you; I briefly died of embarrassment after carrying 47 "
    "devices, your neighbor's microwave, and three walls that clearly hate me."
)
MAX_CHARS = 200
REQUIRED_WORDS = ("embarrassment", "47 devices", "microwave", "walls")


def validate(text):
    """Check that the line satisfies the entry constraints."""
    assert text, "line must not be empty"
    assert "\n" not in text and "\r" not in text, "line must be a single line"
    assert len(text) <= MAX_CHARS, f"line exceeds {MAX_CHARS} characters"
    assert text == text.strip(), "line must not have surrounding whitespace"
    assert text.endswith("."), "line must end with a full stop"
    assert 1 <= len(text.split()) <= 30, "line must stay within 30 words"
    for word in REQUIRED_WORDS:
        assert word in text, f"required phrase missing: {word}"


def main():
    validate(LINE)
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
