"""Write Grandma's one-liner to the output file."""

import os

LINE = (
    "Sweetheart, I put your photo on the fridge and the fridge started "
    "working harder. Call your mother. Love, Grandma"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
