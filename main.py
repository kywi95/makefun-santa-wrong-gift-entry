import os

ENTRY = "That gift was for the you who behaved in January; December you surprised me."

os.makedirs("output", exist_ok=True)
with open("output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")



