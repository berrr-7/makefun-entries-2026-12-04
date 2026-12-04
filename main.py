import os

MAX_CHARS = 140

ENTRY_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
OUTPUT_FILE = "/output/entry.txt"


def load_line():
    with open(ENTRY_FILE, "r", encoding="utf-8") as f:
        return f.read().strip()


def main():
    entry = load_line()
    if len(entry) > MAX_CHARS:
        raise ValueError(
            f"Entry is {len(entry)} characters, exceeding the {MAX_CHARS}-character limit"
        )
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="") as f:
        f.write(entry)
    # Write-back verification: re-read the output and compare to the source line.
    with open(OUTPUT_FILE, "r", encoding="utf-8") as f:
        written = f.read()
    if written != entry:
        raise ValueError("Write-back verification failed: /output/entry.txt does not match entry.txt")


if __name__ == "__main__":
    main()
