#!/usr/bin/env python3
"""Write one brutally honest 'Restart Required' popup line to /output/entry.txt."""

import os

LINE = (
    "Restart Required: in 10 minutes Windows deletes your 40 unsaved tabs — "
    "including the one with the password you never wrote down — because your "
    "deadline is exactly when updates matter most."
)

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
