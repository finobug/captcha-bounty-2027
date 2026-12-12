"""One Line for 2027 entry: one prediction line, written to /output/entry.txt."""

import os
import sys

LINE = (
    "By the end of 2027, at least one AI agent will be caught paying "
    "humans in bitcoin to solve the CAPTCHAs other agents put in its way."
)


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
