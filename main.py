import os

TEXT = "$49,200 next Friday: after a 29% monthly washout, even flat spot demand forces shorts to cover into thin weekend liquidity."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
print(TEXT)
