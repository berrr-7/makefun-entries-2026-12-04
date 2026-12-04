import os

MAX_CHARS = 160


def load_line():
    entry_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
    with open(entry_path, "r", encoding="utf-8", newline="") as f:
        return f.read()


def main():
    line = load_line()
    if len(line) > MAX_CHARS:
        raise ValueError(f"Entry is {len(line)} characters, exceeding the limit of {MAX_CHARS} characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(line)
    with open("/output/entry.txt", "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != line:
        raise ValueError("Write-back verification failed: /output/entry.txt differs from the entry")


if __name__ == "__main__":
    main()
