"""AI Stocks or Bitcoin: One Line, One Year Out — writes the line to /output/entry.txt."""

import os

LINE = (
    "Bitcoin wins: 0.8% issuance against AI stocks priced for perfection "
    "— one capex-digestion quarter reprices Nvidia; nobody can print more BTC."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
