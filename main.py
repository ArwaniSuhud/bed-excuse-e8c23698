#!/usr/bin/env python3
"""Write the bed's one-line excuse to the grader's output file."""

import os

LINE = (
    "I'm keeping you: the fitted sheet survived all four corners, the "
    "pillow's cold on both sides, and I've taken one sock hostage until "
    "you admit I'm better than your inbox."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
