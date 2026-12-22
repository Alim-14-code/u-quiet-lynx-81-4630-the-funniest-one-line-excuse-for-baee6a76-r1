#!/usr/bin/env python3
"""Write one funny excuse for wearing pajamas all day to entry.txt.

The excuse escalates through the day: a harmless morning plan, a noon
witness that keeps receipts, and an evening twist where getting dressed
would tamper with the evidence.
"""

import os

ENTRY = (
    "At 8 my pajamas were 'just till coffee,' by noon the doorbell "
    "camera had logged three appearances, and by 6 changing felt "
    "like destroying evidence."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 200 or "\n" in ENTRY or not ENTRY.strip():
        raise ValueError("entry must be one non-blank line of 1-200 characters")
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
