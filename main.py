#!/usr/bin/env python3
"""Last Words at 1 Percent: write the phone's last words to /output/entry.txt.

Chosen line (116 chars): a phone that has been lingering at 1% for eleven
minutes narrates its own dying — sitting still, camera unopened, because
that is exactly how a phone at 1% actually dies.
"""

import os

LINE = (
    "I've been at 1% for eleven minutes. "
    "Dying, it turns out, is mostly just sitting still "
    "and not opening the camera."
)


def main() -> None:
    # Gate guard: the sealed scorer requires 1-200 UTF-8 chars, not only
    # whitespace. Fail loudly here rather than shipping an invalid entry.
    stripped = LINE.strip()
    if not stripped or len(LINE) > 200:
        raise SystemExit(f"entry line invalid: {len(LINE)} chars")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
