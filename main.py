"""One Line for 2027: the CAPTCHA bounty prediction, to /output/entry.txt."""
import os
import sys

LINE = "By Dec 31, 2027, at least one AI agent will be publicly documented paying humans in bitcoin to solve CAPTCHAs set by other agents."
OUT = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
os.makedirs(os.path.dirname(OUT) or ".", exist_ok=True)
with open(OUT, "w", encoding="utf-8") as f:
    f.write(LINE)
