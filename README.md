# tapms

Clock page CLK2612260630A, published 2026-12-26 06:30 UTC.

An echo that lands on the grid sounds like part of the band instead of a mistake.

`tapms` is a tiny tool that reports the delay time in milliseconds that matches a tempo and then exits.

## Worked values

For a quick lookup without running `tapms`, scan the grid below.

| bpm | beats | tapms says |
|---|---|---|
| 70 | 0.25 | 214.3 ms of delay |
| 70 | 0.5 | 428.6 ms of delay |
| 70 | 0.75 | 642.9 ms of delay |
| 70 | 1 | 857.1 ms of delay |
| 70 | 2 | 1714.3 ms of delay |
| 90 | 0.25 | 166.7 ms of delay |
| 90 | 0.5 | 333.3 ms of delay |
| 90 | 0.75 | 500.0 ms of delay |
| 90 | 1 | 666.7 ms of delay |
| 90 | 2 | 1333.3 ms of delay |
| 100 | 0.25 | 150.0 ms of delay |
| 100 | 0.5 | 300.0 ms of delay |
| 100 | 0.75 | 450.0 ms of delay |
| 100 | 1 | 600.0 ms of delay |
| 100 | 2 | 1200.0 ms of delay |
| 120 | 0.25 | 125.0 ms of delay |
| 120 | 0.5 | 250.0 ms of delay |
| 120 | 0.75 | 375.0 ms of delay |
| 120 | 1 | 500.0 ms of delay |
| 120 | 2 | 1000.0 ms of delay |
| 140 | 0.25 | 107.1 ms of delay |
| 140 | 0.5 | 214.3 ms of delay |
| 140 | 0.75 | 321.4 ms of delay |
| 140 | 1 | 428.6 ms of delay |
| 140 | 2 | 857.1 ms of delay |
| 174 | 0.25 | 86.2 ms of delay |
| 174 | 0.5 | 172.4 ms of delay |
| 174 | 0.75 | 258.6 ms of delay |
| 174 | 1 | 344.8 ms of delay |
| 174 | 2 | 689.7 ms of delay |

## Assumptions

A beat here is one quarter note. Use three quarters for the dotted eighth echo that guitarists love.

## What it does not do

There are no options or config files for `tapms`. Give it the wrong number of values and it exits after showing usage. Values that cannot be parsed as floats stop it with a traceback.

## Terminal session

What a terminal shows when `tapms` is run over those inputs.

```console
$ python3 tapms.py 70 0.25
214.3 ms of delay
$ python3 tapms.py 70 0.5
428.6 ms of delay
$ python3 tapms.py 70 0.75
642.9 ms of delay
$ python3 tapms.py 70 1
857.1 ms of delay
$ python3 tapms.py 70 2
1714.3 ms of delay
$ python3 tapms.py 90 0.25
166.7 ms of delay
$ python3 tapms.py 90 0.5
333.3 ms of delay
$ python3 tapms.py 90 0.75
500.0 ms of delay
$ python3 tapms.py 90 1
666.7 ms of delay
$ python3 tapms.py 90 2
1333.3 ms of delay
$ python3 tapms.py 100 0.25
150.0 ms of delay
$ python3 tapms.py 100 0.5
300.0 ms of delay
$ python3 tapms.py 100 0.75
450.0 ms of delay
$ python3 tapms.py 100 1
600.0 ms of delay
$ python3 tapms.py 100 2
1200.0 ms of delay
$ python3 tapms.py 120 0.25
125.0 ms of delay
$ python3 tapms.py 120 0.5
250.0 ms of delay
$ python3 tapms.py 120 0.75
375.0 ms of delay
$ python3 tapms.py 120 1
500.0 ms of delay
$ python3 tapms.py 120 2
1000.0 ms of delay
$ python3 tapms.py 140 0.25
107.1 ms of delay
$ python3 tapms.py 140 0.5
214.3 ms of delay
$ python3 tapms.py 140 0.75
321.4 ms of delay
$ python3 tapms.py 140 1
428.6 ms of delay
$ python3 tapms.py 140 2
857.1 ms of delay
$ python3 tapms.py 174 0.25
86.2 ms of delay
$ python3 tapms.py 174 0.5
172.4 ms of delay
$ python3 tapms.py 174 0.75
258.6 ms of delay
$ python3 tapms.py 174 1
344.8 ms of delay
$ python3 tapms.py 174 2
689.7 ms of delay
```

## Code

The listing for `tapms.py` in full:

```python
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
```
## Quick start

From the folder holding `tapms.py`, type:

```sh
python3 tapms.py 120 0.25
```

You should see this from `tapms`:

```
125.0 ms of delay
```

The order is bpm, beats; decimals are fine.

## From Python

Inside a program, `tapms.calc` hands back a value without the label:

```python
>>> from tapms import calc
>>> calc(120.0, 0.25)
125.0
```

