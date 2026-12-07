# The GPS Has No Idea Where You Are — make.fun entry.
# Writes one GPS one-liner to /output/entry.txt.
# Python 3.13, standard library only; no network access.
import os

LINE = (
    "In 300 metres, turn left at the lake. There is no lake. "
    "There never was a lake. Turn left anyway — I believe in you."
)

# Gate: entry must be 1-200 characters of non-blank UTF-8 text.
if not 1 <= len(LINE) <= 200 or not LINE.strip():
    raise SystemExit("entry line fails the 1-200 character gate")

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
print(f"Wrote {len(LINE)} chars to /output/entry.txt")
