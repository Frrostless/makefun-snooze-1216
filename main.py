"""The Funniest One-Line Excuse for Hitting Snooze: one line, max 120 chars.

Final-window version: a renegotiated treaty with the alarm.
"""

import os

ENTRY = (
    "The alarm and I renegotiated: it gets nine more minutes of "
    "silence, I get to not be a person until 7:09."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
