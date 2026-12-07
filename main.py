"""make.fun Growth entry: writes one text to /output/entry.txt."""
import os

ENTRY = "I checked on Schrödinger's cat for you: it's fine. It's also not fine. Honestly, the box is the only one of us with any job security."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
