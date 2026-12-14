"""Entry program: write one oversleeping excuse to the output directory."""

import os

LINE = (
    "My sleep app gave me 4% deep sleep, so I stayed in bed "
    "to improve my grade before it reported me to my boss."
)


def check(line):
    """Guard the bounty limits: one line, between 1 and 120 characters."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 120:
        raise ValueError("entry must be 1-120 characters, got %d" % len(line))
    return line


def main():
    line = check(LINE.strip())
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
