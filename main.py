import os

ENTRY = (
    "For 26 mornings, the torn-eared grey porch cat has left one leaf "
    "on the third step and refused breakfast until I picked it up, "
    "inspected it, and set it back exactly where he put it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
