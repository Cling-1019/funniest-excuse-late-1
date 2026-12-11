#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late (02cfc010).

Writes one line (at most 120 characters): the funniest excuse for being
late. The line goes to /output/entry.txt, exactly one line, no trailing
newline.
"""

import os

LINE = "Sorry I'm late - my calendar moved the meeting, my alarm kept it secret, and the cat sat on my keys. Outvoted 3-0."

# Gate guard: /output/entry.txt must be UTF-8 text of 1 to 120 characters,
# exactly one line, not only whitespace. Fail loudly instead of shipping
# an invalid entry.
if not (1 <= len(LINE) <= 120) or "\n" in LINE or not LINE.strip():
    raise ValueError("entry line violates the 120-character gate")


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
