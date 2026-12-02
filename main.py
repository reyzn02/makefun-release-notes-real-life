"""Release Notes From Real Life — one brutally honest changelog line.

Writes a single changelog entry (121 chars) to /output/entry.txt.
The line: a sleep-schedule patch that the user defeated by taking notes
on a documentary about sleep at 2:47 a.m. Flat, factual, unflattering —
no motivational uplift, punch phrase last.
"""

import os

ENTRY = (
    "v1.3.2 \u2014 Sleep schedule patched to 11:00 p.m. "
    "At 2:47 a.m. user was taking notes on a documentary "
    "about sleep. (BUG-0247)"
)


def main() -> None:
    # Self-check against the gate: 1-160 UTF-8 chars, not only whitespace.
    assert 1 <= len(ENTRY) <= 160, "entry length out of gate range"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
