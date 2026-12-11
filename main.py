#!/usr/bin/env python3
"""Entry for make.fun 'Restart Required to Update: The Honest One-Line Popup' bounty.

Writes one line -- a brutally honest restart popup -- to /output/entry.txt.
Standard library only, no network, deterministic.

The line: the popup lists the casualties first (thesis, boarding pass,
the apology finally worded right), gives them 10 seconds to live, admits
the update only renames a menu, and offers a choice that is no choice:
both buttons restart, one of them just slower.
"""

import os

LINE = "Restart required. Your 40 unsaved tabs \u2014 the thesis, the boarding pass, the apology you finally worded right \u2014 die in 10 seconds. The update renames a menu. [Restart] [Restart, but slower]"

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # The gate accepts one line of 1 to 199 characters, not only whitespace.
    assert 1 <= len(LINE) <= 199, "line must be 1-199 characters"
    assert "\n" not in LINE and LINE.strip(), "line must be one non-blank line"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # open() mode 0o644 alone does not guarantee mode 644: this shell's
    # umask is 0007, so force it with chmod after writing.
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
