import os

TEXT = "That 6 p.m. Friday 'quick question' that became my weekend? Next time, send it to the nephew you promoted over me."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
print(TEXT)
