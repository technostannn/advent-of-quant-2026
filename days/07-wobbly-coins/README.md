# Day 7: Santa's Wobbly Coins

*Bayesian estimation. 502 players.*

**My answer:** `[0.54, 0.91] after 6 flips (5 heads)`  
**Rank:** 67 of 502

## The puzzle

Pay to flip a biased coin, then give an interval for its chance of heads. Narrow intervals score more, misses cost ten times as much, and every flip by anyone raises the price for all.

## What the room did

The coins came from two hidden groups, 0.25 to 0.35 and 0.65 to 0.75. Players with 5 or 6 flips did best on average. Those with 16 or more were ruined by the rising price.

## Analysis

Width costs 1 and missing costs 10, so the best interval cuts 10% off each tail of the posterior. With a flat prior and 5 heads in 6, that gives 0.55 to 0.92, almost exactly what I sent.

## What I should have improved

The interval was right for a flat prior. Knowing the two groups would have allowed 0.66 to 0.74 and about 20 more points. Nobody was told about the groups, but a prior that coins sit away from 0.5 and away from the extremes was reasonable.

## Takeaway

> Stop paying for data when the price rises faster than your interval shrinks.

Run `python3 analysis.py` to reproduce the numbers from the room's published data.
