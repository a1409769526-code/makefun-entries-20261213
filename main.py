"""Fridge-light one-liner entry, spoken at 3 a.m."""
from pathlib import Path

LINE = (
    "3 a.m.: you ate the last slice of cheesecake "
    "'to save it from expiring,' then left the empty box "
    "for your sister to blame at breakfast — I saw everything."
)

def main() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")
    print(LINE)

if __name__ == "__main__":
    main()
