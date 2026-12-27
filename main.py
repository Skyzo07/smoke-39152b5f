import os

LINE = (
    "★☆☆☆☆ Ambience: thick. Service: a man waving a baking tray at me. "
    "The chicken was cremated; I provided the only applause, at 85 decibels."
)


def main():
    assert 1 <= len(LINE) <= 180
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
