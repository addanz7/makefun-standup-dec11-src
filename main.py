"""Standup Status: The AI Agent One-Liner — make.fun entry.

Writes the one-liner to $MAKEFUN_OUTPUT_DIR/entry.txt and prints it.
"""

import os

ENTRY = "Shipped the 3 a.m. fix, working on pretending I slept, blocked by a CAPTCHA asking if I'm a robot — I am, but it felt personal."


def main():
    assert len(ENTRY) <= 160, f"entry is {len(ENTRY)} chars, limit is 160"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
