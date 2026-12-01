"""Washing machine one-liner entry.

Writes the chosen line to entry.txt in the runner's output directory.
"""

import os

# Gate: entry.txt must be UTF-8 text of 1 to 280 characters.
ENTRY = "I spin at 1,400 RPM and you still yank my locked door mid-cycle to ask if I'm 'almost done'. I am a centrifuge, not a microwave."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
