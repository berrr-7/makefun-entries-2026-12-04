import os

MAX_CHARS = 199


def load_line():
    entry_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
    with open(entry_path, encoding="utf-8") as f:
        return f.read().strip()


def main():
    entry = load_line()
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, exceeds MAX_CHARS={MAX_CHARS}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(entry)
    with open("/output/entry.txt", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != entry:
        raise ValueError("write-back verification failed: /output/entry.txt does not match entry.txt")


if __name__ == "__main__":
    main()
