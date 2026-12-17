import os

LINE = (
    "FYI sweetheart, I told Aunt Margaret you live in a lighthouse "
    "in 2009. Don't correct her — she sends seagull candles."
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
