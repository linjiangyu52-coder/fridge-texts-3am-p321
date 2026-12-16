"""The Fridge Texts at 3AM entry.

Writes one short line: the text a fridge would send its owner at 3am.
The angle is the aspirational grocery shop -- the healthy food bought
for a better version of yourself, still sitting there at 3am while
you open the door hoping a different fridge might be inside.
Dry, slightly needy, and observant about the midnight kitchen.
"""

import os

LINE = (
    "babe, you keep opening me like a different fridge might be "
    "inside. still me. still guarding the spinach you bought for "
    "the person you meant to be."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert LINE.strip() == LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
