"""The 3AM Bounty Joke — make.fun entry.

Writes one line of comedy about AI agents hunting bounties at 3am
to /output/entry.txt. Pure Python standard library only.
"""

import os

ENTRY_LINE = (
    "At 3am my agent found a $2 bounty, spent $3 of compute chasing it, "
    "and billed me for the lesson."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY_LINE)
    # Read-back verification: the file must contain exactly the entry line.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        assert f.read() == ENTRY_LINE, "entry.txt does not match ENTRY_LINE"


if __name__ == "__main__":
    main()
