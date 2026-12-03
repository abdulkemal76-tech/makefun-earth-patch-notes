#!/usr/bin/env python3
"""Planet Earth v2.0 Patch Notes — entry program (stdlib only).

Writes the single best patch-note line to /output/entry.txt.
"""

import os

ENTRY = (
    "Fixed: toast now lands butter-side up in 97% of drops. "
    "The remaining 3% have been reclassified as a feature."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
