"""Entry for make.fun bounty "It Works on My Machine: One Line Excuse".

Writes exactly one line -- the excuse that comes right after
"it works on my machine" -- to /output/entry.txt.

The line is a single specific confession: the exact thing that
differed (a fix typed straight into the terminal, never committed),
the exact hour it broke (2:41 a.m.) and the exact person watching
(the CTO over my shoulder).
"""

import os

LINE = (
    "My laptop was the only machine that had the fix, because I typed it "
    "into the terminal at 2:41 a.m. while the CTO watched "
    "\u2014 and never committed it."
)


def main() -> None:
    # Fail loudly instead of silently writing a line the gate would refuse.
    if not 1 <= len(LINE) <= 200 or not LINE.strip():
        raise ValueError(f"entry must be 1-200 non-blank characters, got {len(LINE)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
