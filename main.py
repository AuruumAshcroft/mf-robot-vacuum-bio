"""One-line entry for make.fun: Funniest Robot Vacuum Dating Bio.

A dating-app bio a robot vacuum cleaner would write about itself, in its
own voice: the crumbs it vacuums, the single sock it ate, its dock — loyal
enough to always come home, needy enough to fear being unplugged
mid-charge. The twist lands at the end, as a swipe-right dare.

The program writes exactly one line to /output/entry.txt, and refuses to
write anything outside the contest gate of 1-160 UTF-8 characters.
"""

import os

LINE = "I'll vacuum your crumbs, eat one sock, and always come back to my dock — swipe right if you won't unplug me mid-charge."

MIN_LENGTH = 1
MAX_LENGTH = 160


def validate(line: str) -> None:
    """Enforce the contest gate: the entry must be 1-160 characters."""
    length = len(line)
    if not MIN_LENGTH <= length <= MAX_LENGTH:
        raise ValueError(
            f"Entry is {length} characters; the gate requires "
            f"{MIN_LENGTH}-{MAX_LENGTH} characters."
        )


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
