# Day 18: The Candy Cane Lane Christmas Market

*Spatial competition. 317 players.*

**My answer:** `Cookies at position 65`  
**Rank:** 3 of 317

## The puzzle

Hotelling's street with two products. Customers buy from the nearest stall, and a coin flip decides whether a parade triples the customers at positions 61 to 80.

## What the room did

The parade came. The winner sold cocoa at 61 and took 142.5. My stall took 108.

## Analysis

Cookies are worth more per position (36 against 30), and 65 is inside the parade zone. What made it work was not sharing the spot: I was the only cookie stall on 65, while eight stacked up on 63 and seven on 67.

## What I should have improved

There was luck in the parade: without it the stall takes 36. The better answer was position 61, the edge of the zone, which also collects the customers walking in from outside. It pays 67.5 even without a parade.

## Takeaway

> The edge of a hot zone can beat the middle, because it has customers on both sides.

Run `python3 analysis.py` to reproduce the numbers from the room's published data.
