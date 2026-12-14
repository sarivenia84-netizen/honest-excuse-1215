"""One-line honest deadline excuse generator."""

ENTRY_LINE = "I'm sorry it's late. I've drafted and deleted this apology six times, which is exactly how the work went too."


def main():
    import os
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY_LINE + "\n")
    print(ENTRY_LINE)


if __name__ == "__main__":
    main()