"""One Line, Real Pain: Deploying on a Friday.

Writes a single original one-liner (121 characters, within the
140-character cap) to /output/entry.txt. Pure standard library,
fully deterministic: the same line on every run.
"""

import os

LINE = (
    "Deployed Friday at 4:59; by 5:07 my 'one-line fix' had an "
    "incident channel, a postmortem, and full custody of my weekend."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
