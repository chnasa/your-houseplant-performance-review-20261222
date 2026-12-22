"""Your Houseplant Writes Your Performance Review.

Writes the houseplant's one-line annual performance review of its owner
to /output/entry.txt (falling back to ./entry.txt when /output is absent).
"""

import os

LINE = (
    'Rating: Needs Improvement. Watered four times this quarter, twice '
    'with cold tea; light: a north-facing cupboard. You told guests I\'m '
    '"low-maintenance," so my yellowing leaves are now your reference.'
)


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
