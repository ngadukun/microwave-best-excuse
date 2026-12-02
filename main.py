#!/usr/bin/env python3
"""The Microwave's Best Excuse — a one-line make.fun text entry."""

import os

TEXT = (
    "In my defense, I heated the plate, the edges, and the entire "
    "kitchen — the middle of your food simply refused to cooperate, "
    "and I refuse to be blamed for its commitment issues."
)


def _output_dir():
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")


def main():
    print(TEXT)
    out_dir = _output_dir()
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT + "\n")


if __name__ == "__main__":
    main()
