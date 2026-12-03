"""Generate the deterministic one-star review submitted for One-Star Earth.

The validator stays deliberately small so the same review is reproducible in
any standard-library Python environment.
"""

import re
from pathlib import Path


REVIEW = "Every door here needs a different key, card, code, or secret knock, and half of them beep at you. One star; I have conquered interstellar travel and was defeated by a hotel door."


def validate_entry(entry: str) -> bool:
    """Validate the review's type, encoding, length, and sentence limit."""
    if not isinstance(entry, str):
        raise ValueError("entry must be a string")
    try:
        entry.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise ValueError("entry must be valid UTF-8") from exc
    if not entry.strip():
        raise ValueError("entry must not be blank")
    if not 1 <= len(entry) <= 250:
        raise ValueError("entry must be between 1 and 250 characters")
    sentence_count = len(re.findall(r"[.!?]+", entry))
    if sentence_count > 2:
        raise ValueError("entry must contain at most two sentences")
    return True


def main() -> None:
    """Validate REVIEW, write it exactly, and report its character count."""
    validate_entry(REVIEW)
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(REVIEW.encode("utf-8"))
    print(len(REVIEW))


if __name__ == "__main__":
    main()
