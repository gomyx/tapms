#!/usr/bin/env python3
"""tapms: delay time in milliseconds that matches a tempo."""
import sys


def calc(bpm, beats):
    """tapms takes bpm, beats."""
    return round(60000/bpm*beats, 1)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("usage: tapms.py bpm beats")
    tapms_in = [float(x) for x in sys.argv[1:]]
    print(calc(*tapms_in), "ms of delay")
