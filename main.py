import os

# Fortune cookie line, at most 120 characters.
PREFIX = "You will find the bug you hunted all week in production — "
MIDDLE = "it has waited there patiently "
CLOSING = "since Friday."
LINE = PREFIX + MIDDLE + CLOSING
MAX_CHARS = 120

if len(LINE) > MAX_CHARS:
    raise ValueError("line exceeds 120 characters")

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
