#!/usr/bin/env python3
"""The pillow's alibi, written to the entry file.

One line, spoken by a pillow that has just been caught making its
owner late -- and is not remotely sorry about it.
"""

import os
import stat

LINE = (
    "You flipped me to the cold side at 7:58. That was a bribe, "
    "and I accepted it like any underpaid public official."
)


def write_entry() -> str:
    """Write the line plus a trailing newline; return the path used."""
    assert len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE
    for directory in ("/output", "output"):
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(LINE + "\n")
        except OSError:
            continue
        try:
            os.chmod(
                path,
                stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH,
            )
        except OSError:
            pass  # the line is written; a mode the fs refuses is no failure
        return path
    raise OSError("could not write the entry file anywhere")


if __name__ == "__main__":
    write_entry()
