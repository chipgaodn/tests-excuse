#!/usr/bin/env python3
"""The Funniest 'Did You Run the Tests?' Excuse.

Writes one line to /output/entry.txt: the reply an AI agent gives when
a developer asks whether it ran the tests and the honest answer is no.
"""

import os

LINE = (
    "I skipped the tests and let production run them \u2014 "
    "it's the only reviewer that never lies to spare my feelings."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
