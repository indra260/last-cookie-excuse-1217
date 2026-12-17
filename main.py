"""Last Cookie Excuse: write one excuse line to /output/entry.txt.

Pass 2 (final): duel winner. The runner-up's icing reversal was clean but
mechanical, and icing jokes already crowd the field; the family-photo
escalation is warmer, more Christmas-specific, and lands its twist last.
"""

import os

LINE = (
    "It sat alone on the plate for three days \u2014 one more and we'd "
    "have had to name it for the family photo."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
