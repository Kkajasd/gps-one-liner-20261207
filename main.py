#!/usr/bin/env python3
"""GPS one-liner entry for make.fun: The GPS Has No Idea Where You Are.

Writes a single GPS joke line to /output/entry.txt.
Stdlib only, deterministic.
"""

import os

LINE = "Rerouting. I have decided the scenic route is whichever road you are already on. Well done."


def main():
    # Gate self-check (mirrors the sealed scorer): 1-200 chars, not blank.
    # The joke works because the GPS never admits it is lost: it redefines
    # "scenic route" to mean wherever the driver already is, then
    # congratulates them for it -- cheerful machine confidence, no
    # recalculating gag, one spoken line in the navigation voice.
    assert 1 <= len(LINE) <= 200, f"entry length {len(LINE)} outside 1-200"
    assert LINE.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
