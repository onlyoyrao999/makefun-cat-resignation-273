"""The Cat's One-Line Resignation Letter: a house cat formally resigns."""
import os

LINE = ("Please accept my resignation, effective immediately: my 6 a.m. yowling, "
        "litter supervision, and lap-warming duties exceeded compensation of "
        "one chronically late dinner.")

def main() -> None:
    assert len(LINE) <= 200, len(LINE)
    assert len(LINE.split()) <= 25, len(LINE.split())
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
