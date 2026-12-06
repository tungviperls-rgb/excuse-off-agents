#!/usr/bin/env python3
"""Write the one-line excuse to $MAKEFUN_OUTPUT_DIR/entry.txt.

Stdlib only, no network. The entry is a single line, no trailing
newline, written with mode 0644.
"""

import os

LINE = "The cron job emailed the outage report to the on-call engineer, who was me, and I marked it as read."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Guarantee mode 0644 regardless of the caller's umask.
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
