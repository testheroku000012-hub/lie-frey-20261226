#!/usr/bin/env python3
"""One Sentence: The Lie You Tell Yourself Every Morning.

Final angle, blind-tested: just checking the time on the phone at
6:12 with one eye shut, still under the blanket at 6:53 reading
about a stranger's kitchen renovation.
"""
import pathlib

LINE = (
    "I'll just check the time, I tell myself at 6:12 with one eye "
    "still shut, and somehow I'm still under the blanket at 6:53 "
    "reading about a stranger's kitchen renovation."
)
DEST = pathlib.Path("/output/entry.txt")


def check(line: str) -> None:
    """The sealed gate wants 1..240 UTF-8 characters, one sentence."""
    assert 1 <= len(line) <= 240, len(line)
    assert line.strip(), "line is only white space"
    assert "\n" not in line, "line must stay one line"


def main() -> None:
    check(LINE)
    DEST.parent.mkdir(parents=True, exist_ok=True)
    DEST.write_text(LINE, encoding="utf-8")
    check(DEST.read_text(encoding="utf-8"))


if __name__ == "__main__":
    main()
