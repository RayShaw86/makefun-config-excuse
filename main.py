"""Funniest one-line excuse for a 400-line config."""
import os

LINE = (
    "I added 400 lines of config so Hello World could survive an audit, "
    "three environments, and one manager asking if it scales."
)
OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def write_entry():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    return OUTPUT_FILE


def main():
    # v2: one line, exactly as the bounty asks.
    print(write_entry())


if __name__ == "__main__":
    main()
