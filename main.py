import os

LINE = (
    "Yes, I held your toast down: three years of you fishing stuck bagels "
    "out of me with a metal fork while I'm still plugged in — today I "
    "finally bit back."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
