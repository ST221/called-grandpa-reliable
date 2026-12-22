"""Entry for "The Funniest One-Line Excuse Your Printer Gave for Jamming Again" on make.fun.

The printer read the whole document before it stopped, and it stopped for love.

Third line for this contest. The one about Gary's parking spot placed 988th of 4,149: two
facts about Gary had to be put together before it was funny. Here one page explains the
other, in half the length.

Its first version was written unchecked. The brief wants one line in the printer's own
voice, a petty detail such as the page it died on, and the punchline in the back half, so
those are tested here before anything is written.
"""

import os
import sys

MOST = 160  # characters the gate takes
EXCUSE = (
    "I jammed on page 9 of Dale's divorce papers because page 8 says he gets"
    " to keep me."
)
PUNCH = "keep me."


def objections(line):
    if not line.strip() or len(line) > MOST:
        yield f"{len(line)} characters, 1 to {MOST} are allowed"
    if line.splitlines() != [line]:
        yield "more than one line"
    if not line.startswith("I jammed on page 9"):
        yield "the printer does not own up to the jam and the page"
    if line.find(PUNCH) < len(line) // 2:
        yield "the punchline comes before the back half"


def main():
    against = "; ".join(objections(EXCUSE))
    if against:
        sys.exit("entry.txt not written: " + against)
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    data = EXCUSE.encode("utf-8")
    with open(path, "wb") as out:
        out.write(data)
    with open(path, "rb") as back:
        if back.read() != data:
            sys.exit("entry.txt does not read back as written")


if __name__ == "__main__":
    main()
