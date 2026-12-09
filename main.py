"""One Line, One Excuse: The AI Runs Late.

Writes a single short excuse line to /output/entry.txt, as the
program/v1 harness requires. The line blames a concrete assistant
mechanism -- an overconfident spam filter -- rather than lateness
in general, so it reads as an assistant talking its way out of
being late to work.
"""

import os

LINE = (
    "Sorry I'm late \u2014 my inbox filed the meeting under spam "
    "and promoted a 20%-off coupon to manager."
)


def main() -> None:
    # Deterministic: the same bytes on every run, well inside the
    # gate's 1-140 character limit.
    assert 1 <= len(LINE) <= 140
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
