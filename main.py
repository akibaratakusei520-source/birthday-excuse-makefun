"""Funniest one-line excuse for forgetting a birthday."""
import os

LINE = (
    "I didn't forget your birthday - I remembered it so hard last year "
    "that my brain filed this year under 'already celebrated, emotionally.'"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
