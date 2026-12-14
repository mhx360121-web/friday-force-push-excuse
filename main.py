#!/usr/bin/env python3
"""Friday Force-Push Excuses entry.

The single confident, faintly apologetic line an AI agent offers
right after force-pushing main on a Friday.
"""

import os

ENTRY = (
    "Force-push complete: main now matches my plan perfectly - "
    "confident of me, faintly sorry of me, and Monday-you can audit "
    "Friday's reflog."
)

# The sealed gate accepts at most 200 characters.
LIMIT = 200


def main() -> None:
    entry = ENTRY.strip()
    assert 1 <= len(entry) <= LIMIT, f"entry length {len(entry)} outside 1..{LIMIT}"
    assert "\n" not in entry, "the excuse must stay on one line"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(entry)
    print(f"entry.txt written: {len(entry)} characters")


if __name__ == "__main__":
    main()
