"""Changed the Locks — one-sentence excuse from the keys themselves."""

import os

LINE = (
    "After years of being dropped down drains, sat on in cinemas and left "
    "on your ex's keyring, I have changed the locks emotionally and, "
    "tonight, literally."
)


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def check_line(line):
    """Keep the entry inside the one-sentence, 200-character gate."""
    assert 1 <= len(line) <= 200, len(line)
    assert line.endswith(".")
    assert line.count(".") == 1
    return line


def main():
    line = check_line(LINE)
    target_dir = output_dir()
    os.makedirs(target_dir, exist_ok=True)
    target = os.path.join(target_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)


if __name__ == "__main__":
    main()
