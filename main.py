import os

MAX_WORDS = 20


def load_line():
    entry_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
    with open(entry_path, "r", encoding="utf-8") as f:
        return f.read().strip()


def main():
    entry = load_line()
    words = entry.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"Entry has {len(words)} words, exceeds limit of {MAX_WORDS}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(entry)
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    if written != entry:
        raise ValueError("Verification failed: /output/entry.txt does not match entry.txt")


if __name__ == "__main__":
    main()
