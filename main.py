import os

LINE = "I set 14 alarms; they unionized at 6:12 and negotiated a 9:40 start with my blanket."


def main():
    assert 1 <= len(LINE) <= 120, "gate is 1-120 characters"
    assert "\n" not in LINE and "  " not in LINE, "one clean line only"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
