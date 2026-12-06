#!/usr/bin/env python3
"""Vibe Check entry: writes one funny, specific line naming the vibe
this codebase gives off to /output/entry.txt."""

import os

LINE = (
    "My codebase gives off 'one Python file, a LICENSE longer than the code, "
    "and a README pretending this was a real project' energy."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
