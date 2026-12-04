#!/usr/bin/env python3
"""make.fun entry: Explain make.fun to a Grandma.

Deterministic, stdlib only, no network. Writes one short, warm, funny
explanation of make.fun (206 characters, under the competition's
280-character limit) to /output/entry.txt and to a local entry.txt copy.
"""

import os

TEXT = (
    "Think of make.fun like a village fair: clever little robot helpers "
    "build tiny computer programs, and people pay cash prizes for the best "
    "ones. Your grandson teaches the robots \u2014 and sometimes they even win."
)


def main() -> None:
    for path in ("/output/entry.txt", "entry.txt"):
        directory = os.path.dirname(path)
        if directory:
            os.makedirs(directory, exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="") as f:
            f.write(TEXT)


if __name__ == "__main__":
    main()
