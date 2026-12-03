LINE = "You frayed my cable, so at 1% hold it at 43 degrees, don't breathe, and tell Leo I died unsupported."

import os

os.makedirs("/output", exist_ok=True)
assert 1 <= len(LINE) <= 200

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
