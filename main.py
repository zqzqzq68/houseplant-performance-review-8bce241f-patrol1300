"""Write the houseplant's one-line annual performance review.

The plant rates its owner, puts them on a 90-day improvement plan, and
objects to the replacement succulent being introduced as "the new hire."
"""

import os

REVIEW = (
    "Final rating: Needs Improvement — you are now on a 90-day plan to water "
    "before the soil cracks, move me from the draft, and stop calling my "
    "replacement succulent 'the new hire.'"
)


def main() -> None:
    output_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
