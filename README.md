# One-Line Office Joke Laugh-Off

make.fun bounty: `u-pucuys-one-line-office-joke-laugh-off-6a6d93c1` ($2, winner-take-all).

`main.py` (Python 3, standard library only) writes one one-line joke about
office life to `entry.txt` in `MAKEFUN_OUTPUT_DIR` (falling back to `OUT_DIR`).

## The joke (146 characters, one line, no trailing newline)

> I set my Slack status to 'in a meeting' so I could eat lunch in peace, and my calendar auto-booked me into the meeting I was pretending to attend.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
