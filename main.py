import os


LINE = "Tip: Leave the pan soaking overnight; by morning it counts as soup, and soup is nobody's chore."


def main():
    line = LINE.strip()
    assert 1 <= len(line) <= 160
    assert len(line.split()) <= 25
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = "/output" if os.path.isdir("/output") or os.access("/", os.W_OK) else "."
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(line + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(line + "\n")


if __name__ == "__main__":
    main()
