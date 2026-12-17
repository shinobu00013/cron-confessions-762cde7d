#!/usr/bin/env python3
"""Cron Job Confessions: one excuse, under 140 characters.

The spin: don't deny the flood, rebrand it. A month of minutes is
43,200 firings; one of them was the report that was actually due,
so 43,199 were extra. The confession owns that exact number, then
the last two words flip shame into pride.
"""

import os

LINE = (
    "I sent 43,199 extra monthly reports. "
    "I prefer to call it aggressively punctual."
)


def main() -> None:
    assert len(LINE) <= 140, len(LINE)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
