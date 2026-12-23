import os

ENTRY = "Sorry, that gift was meant for someone with your exact name and worse luck."

os.makedirs("output", exist_ok=True)
with open("output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")



