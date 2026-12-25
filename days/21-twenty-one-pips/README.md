# Day 21: Twenty-One Pips

*Non-transitive dice. 319 players.*

**My answer:** none, I missed this day. This is a post-mortem only.

## The puzzle

Paint 21 pips on six faces however you like. Your die plays every other die, comparing all 36 pairs of faces.

## What the room did

7, 6, 6, 1, 1, 0 was the most popular die with 40 players. The best was **7, 7, 3, 3, 1, 0** with a 76.4% win rate.

## Analysis

The popular dice put their pips into 6s and 7s. Two 7s beat or tie every one of those faces, and the 3s beat all the 1s, 2s and 0s they left behind.

## What I would do

I didn't enter this day. With only 331 possible dice, the whole game can be searched in a second once you have a guess at the popular ones.

## Takeaway

> Beat the popular answer, then check that you still do well against everything else.

Run `python3 analysis.py` to reproduce the numbers from the room's published data.
