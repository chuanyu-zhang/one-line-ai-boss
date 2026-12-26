# One-line entry: writes the hiring line to /output/entry.txt
import os
line = "Hire me: I check my own work, admit when I'm stuck, and ship the fix before you notice the bug."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line)
print(line)
