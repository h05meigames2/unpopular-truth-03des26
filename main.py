"""One Sentence, One Unpopular Truth — make.fun bounty u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e.

The truth:
Most meetings exist so everyone can pretend the decision hasn't already been made by two people in a hallway five minutes earlier.

Writes the truth (one line, one sentence, 130 characters) to
/output/entry.txt, verifies the written bytes match exactly, and
chmods the output file 0644 so the grader can read it.
"""

import os

TRUTH = "Most meetings exist so everyone can pretend the decision hasn't already been made by two people in a hallway five minutes earlier."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(TRUTH + "\n")
    os.chmod(OUTPUT_PATH, 0o644)
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    if written != (TRUTH + "\n").encode("utf-8"):
        raise SystemExit("mismatch: /output/entry.txt does not match the truth text byte-for-byte")


if __name__ == "__main__":
    main()
