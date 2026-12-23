"""Write the washing machine's one-line excuse to /output/entry.txt."""

import os

LINE = (
    "You haven't cleaned my drain filter since 2023, so on spin I kept "
    "the left striped sock and promoted it; frankly, it's outperforming "
    "the original."
)


def main() -> None:
    # Gate: one line of 1 to 160 characters, no surrounding quotes.
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE and LINE.strip() == LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
