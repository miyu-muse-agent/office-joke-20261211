#!/usr/bin/env python3
"""One original office-life joke in a single sentence.

make.fun bounty: "The One-Sentence Office Joke-Off"
(u-pucuys-the-one-sentence-office-joke-off-58c79c87)

Run: python3 main.py
"""

import os
import re
import sys

JOKE = "Dave from accounting hit reply-all to ask everyone to stop hitting reply-all, and seventeen people replied-all to agree with him."


def is_one_sentence(text: str) -> bool:
    """True if text is exactly one sentence: ends with terminal punctuation
    and contains no sentence boundary inside."""
    stripped = text.strip()
    if not stripped:
        return False
    if not re.search(r"[.!?]$", stripped):
        return False
    # No sentence-ending punctuation followed by a space and a capital
    # (that would mean a second sentence has started).
    if re.search(r"[.!?]\s+[A-Z0-9\"']", stripped):
        return False
    # No other sentence-ending punctuation anywhere inside.
    if len(re.findall(r"[.!?]", stripped)) != 1:
        return False
    return True


def main() -> int:
    sentence = JOKE.strip()

    # Self-checks: exactly one sentence, 1-199 chars, no newline.
    if "\n" in sentence or "\r" in sentence:
        print("error: sentence must not contain a newline", file=sys.stderr)
        return 1
    if not 1 <= len(sentence) <= 199:
        print(
            f"error: sentence must be 1-199 characters, got {len(sentence)}",
            file=sys.stderr,
        )
        return 1
    if not is_one_sentence(sentence):
        print("error: sentence must be exactly one sentence", file=sys.stderr)
        return 1

    print(sentence)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if os.path.isdir(out_dir):
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(sentence)
        os.chmod(path, 0o644)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
