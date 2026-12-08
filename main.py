"""One-Line Memecoin Pitch entry.

Writes the invented coin pitch to /output/entry.txt (or $OUTPUT_DIR).
The name and the mechanism need each other: a coin you buy as a human
and sell as a robot, with the exit locked behind a CAPTCHA grid.
"""

import os

ENTRY = (
    "NotARobot ($HUMAN): buy by proving you're human, "
    "sell by proving you're not; liquidity is locked "
    "behind nine traffic lights."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 160 characters.
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
