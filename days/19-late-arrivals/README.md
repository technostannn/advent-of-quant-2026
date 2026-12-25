# Day 19: The Late Arrivals

*Timing game. 324 players.*

**My answer:** `13`  
**Rank:** 68 of 324

## The puzzle

A gift-stealing game for three. Arriving later lets you steal, but your own sack gets worse. Choose when to arrive.

## What the room did

The middle arrival was 12. The best was **19**, with a 42.3% win rate.

![The Late Arrivals](../../charts/day-19.png)

## Analysis

The later you move, the more gifts you can choose from. The cost of a slightly worse sack is small, so the best spot is well past the crowd and not just past it.

## What I should have improved

Early analysis pointed at 5 or 6, which would have been terrible at about 28%. Sampling how other people and AI tools answered moved it to 13. The simulation here says to go further, to about the 70th percentile of the crowd.

## Takeaway

> Beating the middle of the crowd is not enough. Aim past most of it.

Run `python3 analysis.py` to reproduce the numbers from the room's published data.
