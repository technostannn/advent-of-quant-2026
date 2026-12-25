# Day 24: Santa's Gift Wall

*Multi-unit auction. 297 players.*

**My answer:** `15:37, 8:20, 7:19, 4:11, 3:7, 2:4, 1:2`  
**Rank:** 38 of 297

## The puzzle

Bid 100 coins over 20 gifts worth 5 to 100. The 30 highest bids on each gift win and pay their own bid. Losing bids are free.

## What the room did

All seven of my bids won, for 200 coins. The best player had 240 and 75 of 297 players won nothing.

![Santa's Gift Wall](../../charts/day-24.png)

## Analysis

I simulated a room of 300 built from sampled AI answers and past crowds, then looked for bids that cleared the predicted cutoffs. 10 of the 20 predictions were within 2 coins.

## What I should have improved

The two most valuable gifts were the bargains. Players were scared of 19 and 20, and those cutoffs were 30 and 25 against my predictions of 43 and 39. I had a feeling about this, and the model talked me out of it. The best 100 coins in hindsight were worth 316.

## Takeaway

> When everyone avoids something, check how cheap that has made it.

Run `python3 analysis.py` to reproduce the numbers from the room's published data.
