"""cat-review-01: One-Star Review, Written by the Cat (make.fun entry).

Writes the entry line to entry.txt: 20 words, 103 characters, inside the
gate of 1-130 characters and about 20 words. Python 3.13, standard
library only, deterministic, no network. Revised after a local test run
confirmed the exact output.
"""

import os

ENTRY = "One star. The chair is warm, the keyboard is mine, yet I am the one who gets moved. Outrageous service."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
