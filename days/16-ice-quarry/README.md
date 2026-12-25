# Day 16: The Ice Quarry

*Congestion. 350 players.*

**My answer:** `Gems 19 to 13, 9, 8, 7, no thief tickets`

## The puzzle

Spend energy digging gems that are shared between their diggers, or buy thief tickets that take a cut from everyone who digs.

## What the room did

230 of 350 players bought thief tickets, so stealing was split too many ways. The best plan was the plain one: the top ten gems and no tickets.

## Analysis

Skipping theft was right. Swapping gems 10, 11 and 12 for 7, 8 and 9 was not: 195 players dug gem 9 and only 121 dug gem 10.

## What I should have improved

That swap avoided a crowd that was not there. The top ten gems scored 0.6065 and mine scored 0.5421.

## Takeaway

> Only deviate from the simple answer when you have evidence of the crowd you are avoiding.

Run `python3 analysis.py` to reproduce the numbers from the room's published data.
