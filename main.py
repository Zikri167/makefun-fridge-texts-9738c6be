"""The Fridge Texts at 3AM: one dry, needy, observant line from the fridge."""

import os

LINE = (
    "i've watched you rehearse 'we have food at home.' "
    "sir, i am the food at home, and it's condiments."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 160 characters, not only white space.
    assert 1 <= len(LINE) <= 160 and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
