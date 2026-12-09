import os

ENTRY = (
    "Sinta, black except three white toes, nudged my blue mug to the "
    "table's edge eleven times, checking I watched; on the twelfth, "
    "when I blinked, she pushed it off."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
