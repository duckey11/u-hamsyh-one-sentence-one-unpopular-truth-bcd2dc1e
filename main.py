import os

SENTENCE = "You're not too busy to reply, you're just too comfortable letting someone else wait for an answer you already decided not to give."

os.makedirs("/output", exist_ok=True)

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(SENTENCE + "\n")

try:
    os.chmod("/output/entry.txt", 0o644)
except OSError:
    pass
