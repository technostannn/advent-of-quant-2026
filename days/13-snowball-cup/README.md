# Day 13: The Snowball Cup

*Tournament betting. 389 players.*

**My answer:** `Back team 1 x10, lay team 16 x10`  
**Rank:** tied 1 of 389

## The puzzle

A 16-team knockout. Back teams you like, lay teams you don't. Teams get weaker when backed and stronger when doubted.

## What the room did

The favourite drew 30% of all backs and fell from strength 20 to 12.7. The weakest team drew 58% of all lays and rose from 2 to 4.3. The favourite reached the final and the weakest team went out in round one.

## Analysis

Even after the crowd's effect, the favourite was the strongest team and the weakest was close to the weakest. Going to the limit on both maximised the spread.

## What I should have improved

This was a tie for first with 26 other players who sent an equivalent bet, and it had real luck in it: the solver gives this bet about a 1 in 3 chance of scoring 70 or more. I would make the same bet again, but I would not call it skill alone.

## Takeaway

> When only rank matters, a high-variance bet with a good average is worth taking.

Run `python3 analysis.py` to reproduce the numbers from the room's published data.
