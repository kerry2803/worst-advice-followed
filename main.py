#!/usr/bin/env python3
"""Write the one-line entry for the make.fun worst-advice bounty."""
import os

ENTRY = (
    "'Tattoo her name; she'll love the commitment.' "
    "My wife is now reading 'Jessica' off my chest while holding our newborn."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY + "\n" or not 1 <= len(ENTRY) <= 140:
        raise SystemExit("entry.txt read-back mismatch")


if __name__ == "__main__":
    main()
