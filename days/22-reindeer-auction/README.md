# Day 22: The Reindeer Auction

*All-pay auction. 295 players.*

**My answer:** `26`  
**Rank:** 4 of 295

## The puzzle

An all-pay auction for 100 carrots. Both sides pay their bid, and only the higher one wins. One bid is used against everyone.

## What the room did

The bids split into a low group under 20 and a high group from 50 up. Only 31 of 295 players bid in the 20s.

![The Reindeer Auction](../../charts/day-22.png)

## Analysis

In equilibrium every bid earns zero. This room was far from it, so there was money in the gap: 26 beat everybody in the low group without paying for a fight with the high group. The best bid was 24 at 21.24, and 26 made 20.77.

## What I should have improved

Very little. 24 instead of 26 would have tied for 1st, and the gap was half a carrot per auction.

## Takeaway

> When bids split into two groups, sit just above the lower one.

Run `python3 analysis.py` to reproduce the numbers from the room's published data.
