import os

LINE = (
    "AI stocks beat Bitcoin over the next 12 months: intelligence now has "
    "a landlord, rent is due every prompt, and Bitcoin owns no building."
)


def main() -> None:
    assert 1 <= len(LINE) <= 180
    assert "AI stocks" in LINE and "Bitcoin" in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
