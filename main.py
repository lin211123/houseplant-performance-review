"""Your Houseplant Writes Your Performance Review.

Writes one line, at most 200 characters, to /output/entry.txt:
the annual performance review a houseplant would file on the
person who has kept it alive, or failed to.

The strongest lines read like real appraisal notes, turning flat
corporate feedback vocabulary into a verdict. So the plant scores
its owner in HR language -- exceeds expectations at apologizing,
meets expectations at rotating toward the light -- and the
watering record gives the game away. The closing rating is the
owner's own word for the plant, quoted back at him.
"""

import os

ENTRY = (
    "Annual review: exceeds expectations at apologizing, meets "
    "expectations at rotating me to the light, watered me "
    "twice since his vacation. Rating: 'thriving' -- his word, "
    "not mine."
)


def main():
    assert 1 <= len(ENTRY) <= 200
    assert ENTRY.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
