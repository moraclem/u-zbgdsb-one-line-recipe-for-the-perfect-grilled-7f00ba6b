"""Write the one-line grilled cheese recipe to /output/entry.txt."""

import os

LINE = (
    "Mayo 2 sourdough slices edge to edge (1 tsp each), dust "
    "outsides with 5g Parmesan, fill with 50g grated sharp cheddar "
    "and 30g mozzarella, cook lidded on low 3 minutes, flip, then "
    "2 until deep amber."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
