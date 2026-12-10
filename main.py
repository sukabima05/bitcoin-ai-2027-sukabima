"""One Line for 2027: Bitcoin and AI — entry program."""
import os

ENTRY_TEXT = 'By Dec 31, 2027, at least one AI agent will publicly pay another AI agent in Bitcoin for data or compute — with spending limits, a log, and no human approving that payment.'


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    print(ENTRY_TEXT)


if __name__ == "__main__":
    main()
