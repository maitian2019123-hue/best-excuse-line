import os

LINE = "Sorry it's late: my cat sat on the keyboard, deleted the ending, and legally I now work for him."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
