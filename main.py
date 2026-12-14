import os

LINE = "At 6:47 I answered my alarm 'hello?', got put on hold until 9:03, so technically I was waiting, not sleeping."


def main():
    assert 1 <= len(LINE) <= 120, "line outside the 1-120 gate"
    assert LINE.strip() and "\n" not in LINE and "  " not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
