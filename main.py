"""One exact Bitcoin closing price call for 7 December.

The crash left thin weekend bids underneath.
A break of the low can force liquidations.
Those forced sales push the close lower.
Spot buying only absorbs the flush late.
So the call sits beneath the crash low.
One dollar price carries the whole view.
One sentence carries the mechanism behind it.
The program fetches nothing while it runs.
No account or key is needed to run it.
Every run writes the exact same bytes.
The gate file is the only output made.
A trailing newline ends the single line.
"""

import os

CALL = (
    "Binance BTC/USDT closes at $40,385 as thin weekend bids collapse, "
    "triggering cascading liquidations beneath the crash low before "
    "spot buying absorbs the flush.\n"
)


def output_path():
    """Return where the gate file belongs.

    A mounted output folder wins when present.
    Otherwise the current folder is used.
    That keeps local runs simple to inspect.
    """
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return "entry.txt"


def main():
    """Write the call once, then stop."""
    with open(output_path(), "w", encoding="utf-8", newline="\n") as handle:
        handle.write(CALL)


if __name__ == "__main__":
    main()
