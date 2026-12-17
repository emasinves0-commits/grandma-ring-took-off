import os

LINE = (
    "I'm so proud of you, honey. I can tell from the haircut "
    "and the job and the ring you took off."
)


def main():
    assert 1 <= len(LINE) <= 120
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
