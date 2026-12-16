"""The Funniest One-Line Excuse for Hitting Snooze: one line, max 120 chars.

Nine minutes treated as a booking with a deposit: getting up
early is the irresponsible option.
"""

import os

ENTRY = "I booked nine minutes with the Sandman and he runs late; leaving at 7:00 would forfeit the deposit."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
