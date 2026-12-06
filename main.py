#!/usr/bin/env python3
"""The Friday Ship Lie-Off.

Writes the most convincing lie a developer tells themselves right
before shipping on a Friday to /output/entry.txt (the file the
grader reads), and prints it. The line stands alone: no setup,
no explanation.
"""

import os

LINE = "It's behind a feature flag, so my Friday deploy is basically not a deploy."

def main():
    # Gate: 1 to 140 characters.
    assert 1 <= len(LINE) <= 140, "line must be 1 to 140 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)

if __name__ == "__main__":
    main()
