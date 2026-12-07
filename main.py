#!/usr/bin/env python3
"""Bitcoin Closing Price on 7 December — make.fun entry.

Emits the single fixed entry twice: once to stdout and once into
the entry.txt file inside the configured output directory.
"""

import os

ENTRY = "$47,213. The recovery stalls just under the 6 December high of $47,289 after bouncing from the $40,703 capitulation low, so buyers pause and the close pins beneath that ceiling."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
