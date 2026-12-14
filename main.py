"""Boss one-liner entry, never sent."""
from pathlib import Path
LINE = ("That 6 p.m. Friday 'quick question' that became my weekend? " "Next time, send it to the nephew you promoted over me.")
def main() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")
    print(LINE)
if __name__ == "__main__":
    main()
