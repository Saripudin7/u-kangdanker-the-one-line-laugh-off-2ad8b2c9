"""The One-Line Laugh-Off entry.

Writes a single original one-liner to /output/entry.txt (or the directory
named by MAKEFUN_OUTPUT when set, for local testing).
"""

import os

ENTRY = (
    "My smartwatch congratulated me on burning 400 calories "
    "\u2014 I was just angrily pacing while my Wi-Fi was down."
)

MAX_CHARS = 200


def main():
    # Gate guard: the sealed scorer requires UTF-8 text of 1 to 200
    # characters, not only white space.
    if not (1 <= len(ENTRY) <= MAX_CHARS):
        raise ValueError(
            "entry must be 1-200 characters, got %d" % len(ENTRY)
        )
    if not ENTRY.strip():
        raise ValueError("entry must not be only white space")
    output_dir = os.environ.get("MAKEFUN_OUTPUT", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
