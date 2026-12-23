import os

LINE = "3 PM, empty since 11. Refill me or Dave gets custody: he refills, he rinses, he cares."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
