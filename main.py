"""Entry program: writes the judged one-line text to /output/entry.txt.

Revised to build the line from two parts, so the setup and the punchline
can be reviewed separately; the written bytes are unchanged.
"""
from pathlib import Path

SETUP = (
    "Out of office: my human is on vacation, so I am covering the sunbeam, "
    "the keyboard, and all urgent naps; for anything else, leave a treat"
)
PUNCHLINE = "and I will ignore it in order of importance."


def entry_text():
    # One line only: the gate caps the entry at 200 characters.
    line = " ".join((SETUP, PUNCHLINE))
    assert len(line) <= 200, len(line)
    return line + "\n"


def main():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(entry_text(), encoding="utf-8")


if __name__ == "__main__":
    main()
