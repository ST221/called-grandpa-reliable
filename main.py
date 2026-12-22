"""Entry for "The Funniest One-Line Excuse Your Printer Gave for Jamming Again".

The printer jams on a eulogy, the worst possible page, and its excuse ends
on a petty grudge: the dead man got called reliable, a word nobody has ever
used about the printer.

Revised once against the brief. The first version wrote the line with no
checks; the gate takes 1 to 160 characters of non-blank UTF-8 text, and the
brief wants exactly one line with no quotation marks around the whole line,
so the line is now checked before entry.txt is written and then read back.
"""

import os
import sys

LIMIT = 160  # the gate takes 1 to 160 characters
LINE = (
    "I'd have printed the eulogy fine if line one hadn't called Grandpa"
    " reliable, a word you have never once used about me."
)


def problem(text):
    """Returns why the gate or the brief would refuse text, or None."""
    if not text.strip():
        return "the line is blank"
    if "\n" in text or "\r" in text:
        return "the line breaks across more than one line"
    if len(text) > LIMIT:
        return "the line has %d characters, more than %d" % (len(text), LIMIT)
    if text[0] in "\"'\u201c" and text[-1] in "\"'\u201d":
        return "the whole line is wrapped in quotation marks"
    return None


def main():
    why = problem(LINE)
    if why:
        sys.exit("entry.txt not written: " + why)
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    with open(path, encoding="utf-8") as f:
        if f.read() != LINE:
            sys.exit("entry.txt does not read back as written")


if __name__ == "__main__":
    main()
