# ETH Tomorrow forecast writer for the make.fun bounty
# "ETH Tomorrow: Sharpest Price Call Wins $3" (u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0).
#
# This program writes a single short ETH price forecast to entry.txt
# inside the output directory. It uses only the Python standard library,
# makes no network calls, and is deterministic: every run produces the
# exact same bytes.
#
# The output directory is taken from the MAKEFUN_OUTPUT_DIR environment
# variable when set, otherwise it defaults to ./output relative to the
# current working directory. The program only clears the contents of the
# output directory when it needs to; it never deletes the directory
# itself.

import os
import shutil
import sys

FORECAST = (
    "ETH closes Sunday, December 6 near $1,195, sweeping $1,243. That "
    "low is a liquidation wick, not a floor: one hour liquidated $2.29B "
    "of positions. Positioning barely reset -- OKX ETH open interest "
    "fell only 9% and most accounts are still long, so forced sellers "
    "stay. The driver is a repricing still underway -- the NSA-CISA "
    "quantum statement and FOCIL's removal from Hegota -- as spot ETFs "
    "log 14 straight outflow days totalling $957M, with no Sunday "
    "institutional bid. Invalid if ETH prints a 4-hour close above "
    "$1,383, reclaiming Brandt's support."
)


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "output"


def clear_contents(directory):
    """Remove everything inside directory, but never directory itself."""
    for name in os.listdir(directory):
        path = os.path.join(directory, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)


def main():
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    clear_contents(directory)
    target = os.path.join(directory, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(FORECAST + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
