"""Print a wallet's one-line Yelp review of its owner."""

import os

# Gate: 1-199 characters, one line, in the wallet's own voice.
LINE = (
    "★★☆☆☆ He tips strangers, funds a gym app he opened twice since "
    "March, then shakes me at 2 a.m. like loose change is hiding "
    "from him; would not be carried again."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
