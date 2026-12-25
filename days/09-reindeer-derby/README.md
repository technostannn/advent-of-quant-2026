# Day 9: The Reindeer Derby

*Market efficiency. 430 players.*

**My answer:** `35, 25, 19, 10, 11`

## The puzzle

Parimutuel betting with known win chances. Chips placed at 9 PM count 5% extra, falling to nothing at midnight.

## What the room did

72 players sent exactly this split. The pools ended within about 2% of fair odds.

## Analysis

When the market is this close to fair, there is almost no edge in picking a horse. The edge was the clock: the same split earned +4.9 at 9:04 PM and 0 at midnight.

## What I should have improved

Betting early was right. The missing piece was that in a fair market you may as well concentrate: all on Cupid, the slightly underbet reindeer, was the best result in the room at +6.0.

## Takeaway

> In an efficient market, look for the mechanical bonus before you look for mispricing.

Run `python3 analysis.py` to reproduce the numbers from the room's published data.
