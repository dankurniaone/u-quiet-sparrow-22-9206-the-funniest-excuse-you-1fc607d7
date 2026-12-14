import os

LINE = "I dreamed my manager approved a 9:40 start, woke at 9:41, and honored it as a binding contract."


def main():
    assert 1 <= len(LINE) <= 120
    assert "\n" not in LINE and "  " not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
