# Day 2: Santa's Gift Delivery

*Blotto. 582 players.*

**My answer:** `0, 0, 2, 2, 23, 0, 73`

## The puzzle

Colonel Blotto. Split 100 reindeer over seven regions worth 1, 2, 3, 5, 8, 13 and 21 points. More reindeer takes a region, and more points wins the match. Everyone plays everyone.

## What the room did

On average the room sent 44 to the 21-point region and about 19 each to the 8 and 13-point regions. The best score was 81.5% of matches.

## Analysis

The regions total 53 points, so 27 wins. My split aimed at 21 + 8 = 29 and almost ignored everything else. It wins with only two regions, but it also loses the match whenever either one is lost.

## What I should have improved

23 on the 8-point region was not enough: it lost to the common 26 and 31 there whenever Asia was not safe either. The best split in the room moved to 5, 0, 0, 20, 1, 1, 73, which wins with 21 + 5 plus one tiny region and avoids the crowded 8 and 13-point fights.

## Takeaway

> Find the cheapest winning set of regions, then ask which of those regions the room is also fighting over.

Run `python3 analysis.py` to reproduce the numbers from the room's published data.
