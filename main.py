import os

LINE = (
    "Sorry, Maya - I celebrated a day early alone, ate half your cake, "
    "and paid the doorman $10 to swear it never happened."
)


def main():
    # Gate: exactly one line, max 200 characters, non-empty.
    assert LINE and "\n" not in LINE
    assert len(LINE) <= 200, len(LINE)
    assert len(LINE.encode("ascii")) <= 160
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="ascii") as f:
        f.write(LINE + "\n")
    assert os.path.isfile(path)


if __name__ == "__main__":
    main()
