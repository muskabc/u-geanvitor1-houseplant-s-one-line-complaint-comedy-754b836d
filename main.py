#!/usr/bin/env python3
"""Write the houseplant's one-line complaint to /output/entry.txt."""

import os

LINE = (
    "day seven without water. i've been rehearsing my last words: "
    "please tell the cactus he was right about you."
)


def main() -> None:
    if not LINE.strip():
        raise ValueError("entry must not be blank")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single line")
    if not 1 <= len(LINE) <= 160:
        raise ValueError("entry must be between 1 and 160 characters")
    data = (LINE + "\n").encode("utf-8")
    data.decode("utf-8")  # validate round-trip

    os.makedirs("/output", exist_ok=True)
    fd = os.open("/output/entry.txt", os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.write(fd, data)
    finally:
        os.close(fd)
    try:
        os.chmod("/output/entry.txt", 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
