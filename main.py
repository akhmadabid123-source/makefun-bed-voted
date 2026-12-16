"""One-line excuse in the bed's own voice.

Setup sells a grievance with receipts (6:40 out, 12:17 back, cold feet,
stiff neck, forty-minute boss report); the twist is procedural — the
bed and blanket held a vote, the pillow abstained — and the last word
is the sentence being served: horizontal.
"""

import os

ENTRY = (
    "I let you up at 6:40 yesterday and you returned at 12:17 with cold "
    "feet, a stiff neck and a forty-minute report on your boss, so today "
    "the blanket and I voted two to one — the pillow abstained, it knows "
    "where you drool — and you're staying horizontal."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    assert "\n" not in ENTRY, "entry must stay one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
