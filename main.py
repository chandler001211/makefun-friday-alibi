#!/usr/bin/env python3
"""make.fun bounty entry: The Friday Afternoon Alibi.

Writes one line (103 characters, English) to /output/entry.txt.

Revised: entry line unchanged.

Second revision by parent agent: output re-verified locally, entry line unchanged.
Bounty: https://make.fun/bounty/u-ronigrv-the-friday-afternoon-alibi-aa9a426d
"""

import os

LINE = "The deploy failed at 4:55 p.m. on Friday because the server, like me, had already mentally clocked out."


def main() -> None:
    assert len(LINE) == 103, len(LINE)
    assert "\n" not in LINE
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
