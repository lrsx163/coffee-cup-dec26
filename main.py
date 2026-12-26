"""I Can Unmake You by 3:05

One text message (136 characters) from an empty coffee mug at 3 PM,
begging its human for an afternoon refill. Written for the make.fun
competition "What an Empty Coffee Cup Would Text You at 3 PM".
"""

import os

# The mug's single text: possessive, specific, and faintly threatening.
TEXT = (
    "it's 3pm, your mug is EMPTY, and you refilled the WATER BOTTLE "
    "first?? i made you a person at 8:47. i can unmake you by 3:05. "
    "refill me."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(TEXT)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
