"""One Word for the Boss entry.

Writes exactly one word describing a boss to /output/entry.txt.
Gate: UTF-8 text of 1 to 30 characters, not only white space.
"""

import os

ENTRY = "seagull"
OUTPUT_PATH = "/output/entry.txt"


def validate(text):
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if len(text) < 1 or len(text) > 30:
        raise ValueError("entry must be 1 to 30 characters")
    if text.strip() == "":
        raise ValueError("entry must not be only white space")
    if any(character.isspace() for character in text):
        raise ValueError("entry must be a single word with no spaces")
    if len(text.split()) != 1:
        raise ValueError("entry must be exactly one word")
    if not text.isalpha():
        raise ValueError("entry must contain letters only")
    if any(ord(character) < 32 or ord(character) == 127 for character in text):
        raise ValueError("entry must not contain control characters")
    if "\u2014" in text or "\u2013" in text:
        raise ValueError("entry must not contain an em dash or en dash")
    encoded = text.encode("utf-8")
    if encoded.decode("utf-8") != text:
        raise ValueError("entry must round-trip as UTF-8")
    return encoded


def main():
    encoded = validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(encoded)
    with open(OUTPUT_PATH, "rb") as handle:
        written = handle.read()
    if written != encoded:
        raise ValueError("written bytes do not match the entry")
    if written.decode("utf-8") != ENTRY:
        raise ValueError("readback text does not match the entry")
    if written.endswith(b"\n") or written.endswith(b"\r"):
        raise ValueError("entry file must not end with a newline")


if __name__ == "__main__":
    main()
