import os

# Revised: tighter timestamp report, sock confession, treats-as-medal punchline.
# 124 characters, inside the 1-160 gate.
LINE = (
    "8:04 you left. 8:07 the mailman attacked. i saved the house, ate one "
    "sock in combat, and i'm now accepting treats as a medal"
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
