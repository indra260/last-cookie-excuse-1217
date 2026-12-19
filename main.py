"""Write the last-cookie excuse line for the grader.

Revision pass: excuse first, as the judge brief demands — the opening
words plead family peace before any joke arrives. The eight-versus-one
arithmetic makes the dilemma instant, and the final word reframes the
eater as a volunteer villain rather than a thief, so the twist lands
last with nothing after it. At 86 characters the line sits well inside
the 120-character gate and reads in one breath.
"""

import os

EXCUSE = (
    "I ate it for family peace: eight people, one cookie, "
    "and I volunteered as the villain."
)


def main() -> None:
    # Final pass: fail loudly rather than ever ship an over-length line.
    assert len(EXCUSE) <= 120, len(EXCUSE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)


if __name__ == "__main__":
    main()
