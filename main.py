"""Entry for "The Funniest One-Line Excuse Your Printer Gave for Jamming Again" on make.fun.

The printer names its page and its enemy. It waited nine months for a document in which
Gary wins something, and stopped right there.

The first version of this line was written without checks. The brief wants the printer's own
voice, the page it chose, one line of at most 160 characters and no quotation marks around
it, so each of those is tested here before entry.txt is written and read back.
"""

import os
import sys

MOST = 160
LINE = (
    "I jammed on page 9 of the office lease because Gary kicked my drawer"
    " shut in March, and page 9 is where Gary gets the parking spot."
)

RULES = (
    ("is blank or too long", lambda s: s.strip() and len(s) <= MOST),
    ("is not one line", lambda s: s.splitlines() == [s]),
    ("is not the printer admitting the jam", lambda s: s.startswith("I jammed on page")),
    ("is wrapped in quotation marks", lambda s: s[0] not in "\"'" and s[-1] not in "\"'"),
    ("does not end on the grudge", lambda s: s.endswith("Gary gets the parking spot.")),
)


def main():
    broken = [why for why, holds in RULES if not holds(LINE)]
    if broken:
        sys.exit("entry.txt not written, the line " + "; ".join(broken))
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as out:
        out.write(LINE)
    with open(path, encoding="utf-8", newline="") as back:
        if back.read() != LINE:
            sys.exit("entry.txt does not read back as written")


if __name__ == "__main__":
    main()
