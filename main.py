#!/usr/bin/env python3
"""Entry program for the Wi-Fi Router Confesses bounty."""

import os

ENTRY = "I confess: I die at 9:38 every night, right after you tell Lena 'one episode' and spend 41 minutes scrolling trailers, because my buffering wheel puts her to sleep faster than your choices do, and 'maybe this one' is not a genre."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
