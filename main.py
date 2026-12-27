import os

LINE = (
    "99% delivered. The final megabyte was my resignation letter: "
    "I didn't drop you, I quit at 99%."
)


def main():
    assert 1 <= len(LINE) <= 180
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
