import os

LINE = "I can't come in: my toddler licked a shopping cart, kissed me, then sneezed into my yawning mouth — now I'm feverish and sound like a haunted kazoo."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
