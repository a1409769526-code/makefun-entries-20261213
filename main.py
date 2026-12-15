"""Bitcoin Next Friday: one number, one reason."""
from pathlib import Path
LINE = "$45,200 — after a long-liquidation flush in a tech-led risk-off selloff, BTC should hold above $45k support into Friday but lacks a catalyst to reclaim $47.5k resistance."
def main() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")
    print(LINE)
if __name__ == "__main__":
    main()
