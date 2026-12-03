#!/usr/bin/env python3
"""One Sentence, One Unpopular Truth - make.fun entry.

Writes exactly one sentence to /output/entry.txt.
"""

import os

ENTRY = "Most meetings exist so everyone can pretend the decision hasn't already been made by two people in a hallway five minutes earlier."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
