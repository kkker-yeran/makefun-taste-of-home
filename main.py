#!/usr/bin/env python3
"""Write a one-line home recipe to /output/entry.txt."""

import argparse
import os
import sys

ENTRY = "Tomato-and-egg noodles taste like home only if you fry the eggs first in scallion oil until their edges frizzle, let ripe tomatoes collapse into a glossy, jammy sauce, and toss the noodles through with a splash of their starchy water — plus Dad's rule: taste, sigh loudly, then add the pinch of sugar you swore you didn't need."
DEFAULT_OUTPUT_PATH = "/output/entry.txt"
MIN_ENTRY_LENGTH = 40
MAX_ENTRY_LENGTH = 500


def validate_entry(text):
    if not isinstance(text, str) or not text.strip():
        raise ValueError("entry must not be empty")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if len(text) < MIN_ENTRY_LENGTH:
        raise ValueError(f"entry must be at least {MIN_ENTRY_LENGTH} characters")
    if len(text) > MAX_ENTRY_LENGTH:
        raise ValueError(f"entry must be at most {MAX_ENTRY_LENGTH} characters")
    if "\n" in text or "\r" in text or "\t" in text:
        raise ValueError("entry must be a single line without tabs")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("entry must not contain control characters")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")
    if not text.endswith((".", "!", "?")):
        raise ValueError("entry must end with sentence punctuation")
    return text


def write_entry(path, text):
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Write a one-line home recipe: a dish and the trick that makes it taste like home."
    )
    parser.add_argument("--output", default=DEFAULT_OUTPUT_PATH)
    args = parser.parse_args(argv)
    try:
        text = validate_entry(ENTRY)
        write_entry(args.output, text)
    except Exception as exc:
        print(f"error: failed to write entry to {args.output}: {exc}", file=sys.stderr)
        return 1
    print(
        f"wrote one line ({len(text.split())} words, {len(text)} characters, "
        f"{len(text.encode('utf-8'))} bytes) to {args.output}"
    )
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
