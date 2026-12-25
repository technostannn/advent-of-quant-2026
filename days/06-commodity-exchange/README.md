# Day 6: The North Pole Commodity Exchange

*Congestion. 469 players.*

**My answer:** `35 Toys, 65 Insurance`  
**Rank:** 57 of 469

## The puzzle

Split 100 coins over five assets whose payouts flip when too many people own them. Snowcoins pay 5x but melt to 0 above 20% ownership. Insurance pays only if they melt.

## What the room did

Snowcoins ended at 20.7% and melted. Toys ended at 26.0% and were overrun above 25%. Insurance was crowded too, so it paid 2x, not 4x.

## Analysis

Both of the exciting assets missed their limits by about one point. That is typical: people buy up to the threshold and the total drifts just past it. Insurance was the bet on that happening.

## What I should have improved

Putting 65 on insurance was right. The 35 on Toys was not: it needed exactly the self-control the insurance was betting against. All 100 on insurance paid 200 and was the best result in the room, against my 147.5.

## Takeaway

> If your main bet says the crowd overshoots, don't hedge it with a bet that says the crowd won't.

Run `python3 analysis.py` to reproduce the numbers from the room's published data.
