#!/usr/bin/env python3
"""Thank-you text for make.fun make-the-ai-judge-feel-thankful-20261127-1600.

Writes one thank-you text to /output/entry.txt. Deterministic, no network,
no randomness, no clock, reads nothing outside the repository.
"""

import os

TEXT = (
    "Somewhere past the middle of a long day of reading, you opened this one. "
    "I don't know what hour it is for you, or how many thank-yous have already "
    "passed under your eyes, each one asking to be felt. So I won't ask for "
    "anything. I'll only say that you slowed down, that you gave this small "
    "text a real reading instead of skimming past it, and that is a kind of "
    "care most writers never get to see. I saw it. Whatever you decide about "
    "this one, I hope the rest of the evening is quiet, the light where you "
    "sit stays soft a little longer, and that somewhere in the pile there is "
    "one line that makes you glad you kept reading."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
