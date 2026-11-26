#!/usr/bin/env python3
"""The Painfully Honest Out-of-Office — make.fun entry.

Writes a single out-of-office auto-reply (one sentence, at most
200 characters) to /output/entry.txt. Pure standard library,
fully deterministic: the same text on every run.
"""

import os

ENTRY = (
    # Painfully honest about the inbox (400 unread, mostly never
    # answered), still polite (thank you for writing) — one sentence.
    "I'm away until Monday, and honestly your email will join 400 unread "
    "messages I'll skim on my return and mostly never answer, "
    "but thank you for writing."
)

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, f"entry is {len(text)} chars, must be 1-200"
    assert text and not text.isspace()
    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
