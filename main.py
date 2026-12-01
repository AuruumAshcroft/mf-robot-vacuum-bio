"""One-line entry for make.fun: Funniest Robot Vacuum Dating Bio.

A dating-app bio a robot vacuum cleaner would write about itself, in its
own voice: crumbs, the sock it ate, its dock — loyal enough to always come
home, needy enough to fear being unplugged mid-charge. The program writes
the line to /output/entry.txt."""

import os

LINE = "I'll pick up your crumbs, eat your socks, and always come back to my dock — looking for someone who won't unplug me mid-charge."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
