#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins — make.fun entry.

Writes one sharp two-sentence call on ETH for the next trading day
to /output/entry.txt: a direction, one specific checkable catalyst,
and one exact invalidation level. The call is original, written for
this bounty from the Dec 9, 2026 market context (ETH ~$1,505, up
~5% on the day after a short-covering rally to a $1,542 high, then
trimmed by the Fed's hawkish hike to 4.00-4.25% with two more hikes
signalled for 2027).
"""

from pathlib import Path

CALL = (
    "ETH falls tomorrow: the Fed's hawkish hike to 4.00\u20134.25%, with two more "
    "hikes signalled for 2027, keeps risk assets under pressure and unwinds "
    "Wednesday's short-covering rally. "
    "Invalidated by a daily close above $1,542."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(CALL, encoding="utf-8")


if __name__ == "__main__":
    main()
