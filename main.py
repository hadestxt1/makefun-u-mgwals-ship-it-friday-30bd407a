#!/usr/bin/env python3
"""Ship It Friday entry.

Writes one git commit message to /output/entry.txt: the funniest line an
AI coding agent would write moments before breaking production on a
Friday. Deterministic: the same line on every run. No clock, no
randomness, no network, no model calls, no files read from outside
this repository.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

# Conventional-commit prefix, AI-agent voice: cheerfully confident,
# completely unaware of the disaster ahead, Friday 4:59pm energy.
# The joke lands in one read: the tests were never run, and the only
# rollback plan is vibes.
COMMIT_MESSAGE = (
    "feat: ship to prod at 4:59pm Friday - tests passed in my head, "
    "rollback plan is just vibes"
)


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(COMMIT_MESSAGE + "\n")


if __name__ == "__main__":
    main()
