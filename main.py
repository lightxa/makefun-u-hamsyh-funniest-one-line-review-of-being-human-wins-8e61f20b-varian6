#!/usr/bin/env python3
"""Write one single-sentence product review of being human."""

import re
from pathlib import Path

REVIEW = (
    "Shipped without a manual, warranty void if opened, and support "
    "just says have you tried sleeping on it \u2605\u2605\u2605\u2606\u2606"
)


def validate(text: str) -> None:
    if not text or text != text.strip() or "\n" in text:
        raise ValueError("review must be one trimmed line")
    if len(text) > 180:
        raise ValueError("review exceeds 180 characters")
    words = text.split()
    if len(words) > 25:
        raise ValueError("review exceeds 25 words")
    if len(re.findall(r"[.!?]", text)) > 0:
        raise ValueError("review must be a single sentence")
    if not re.search(r"(?:[\u2605\u2606]{5}|\d\s*/\s*5\s+stars)$", text):
        raise ValueError("review must close with a star rating")


def main() -> None:
    validate(REVIEW)
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(REVIEW + "\n", encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(REVIEW + "\n", encoding="utf-8")
    print(REVIEW)
    print(f"words={len(REVIEW.split())} chars={len(REVIEW)}")


if __name__ == "__main__":
    main()
