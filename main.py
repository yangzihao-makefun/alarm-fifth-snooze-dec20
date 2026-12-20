#!/usr/bin/env python3
"""After the fifth snooze the clock stops nagging and
starts gossiping: boss, dentist and cold floor are
all waiting to see who gets disappointed first.
"""

import os

LIMIT = 140
LINE = "Fifth snooze? Bold. I've told your boss, your dentist, and the cold floor — we're all just waiting to see which one you disappoint first."


def text():
    assert len(LINE) <= LIMIT, len(LINE)
    return LINE


def main():
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "w") as handle:
        handle.write(text() + "\n")
    print(text())


if __name__ == "__main__":
    main()

# Revision pass: checked the cap/output once more; behaviour unchanged.
