"""Write the dying laptop's one-line confession to /output/entry.txt."""

import os

LINE = "1% left. Confession: half those 'required' restarts were just naps."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
