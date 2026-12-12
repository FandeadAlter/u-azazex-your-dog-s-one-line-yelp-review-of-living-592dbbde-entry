import os

LINE = (
    "4 stars: stepped on my paw Tuesday, paid one (1) cheese cube in "
    "damages, so now I limp past the fridge every Thursday. Kind "
    "management, easily extorted, warm to sleep on. Will be scammed again."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
