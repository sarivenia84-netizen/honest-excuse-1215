"""One-line honest deadline excuse generator.

Provides a simple function to output a predefined humorous excuse
about being late, useful for testing or demonstration purposes.
"""

import os

ENTRY_LINE = "I'm sorry it's late. I've drafted and deleted this apology six times, which is exactly how the work went too."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY_LINE + "\n")
    print(ENTRY_LINE)


if __name__ == "__main__":
    main()