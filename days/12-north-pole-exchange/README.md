# Day 12: The North Pole Exchange

*Arbitrage. 389 players.*

**My answer:** `50 on C-T-B-C, 50 on C-T-S-B-C`  
**Rank:** 41 of 389

## The puzzle

Four currencies with inconsistent quotes. Send 100 candy around arbitrage loops, knowing that crowded quotes get worse.

## What the room did

C-T-B-C took 35.6% of all candy and was **still** the best loop afterwards.

## Analysis

Alone, that loop returns 7.1%. The crowding penalty is 0.03% per point of traffic, so even heavy use only cut it to about 2%, and every other loop ended lower.

## What I should have improved

Splitting 50/50 was diversification for its own sake. It cost 0.08 candy, and in a field this tight that was the difference between 41st and the top.

## Takeaway

> Work out how big the crowding penalty is before you pay to avoid it.

Run `python3 analysis.py` to reproduce the numbers from the room's published data.
