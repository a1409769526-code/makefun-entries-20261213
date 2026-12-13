import os

TEXT = "3 a.m.: you ate the last slice of cheesecake 'to save it from expiring,' then left the empty box for your sister to blame at breakfast — I saw everything."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
print(TEXT)
