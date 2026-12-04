import os

ENTRY_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


MAX_WORDS = 20


def load_line():
    with open(ENTRY_FILE, encoding="utf-8") as f:
        return f.read().strip()


def main():
    entry = load_line()
    words = entry.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"entry has {len(words)} words, exceeds MAX_WORDS={MAX_WORDS}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(entry)
    # Write-back verification: re-read the output and compare with the source line.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    if written != entry:
        raise ValueError("write-back verification failed: /output/entry.txt does not match entry.txt")


if __name__ == "__main__":
    main()
