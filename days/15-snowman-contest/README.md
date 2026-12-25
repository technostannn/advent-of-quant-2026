# Day 15: The Snowman Contest

*Optimal stopping. 376 players.*

**My answer:** `19`

## The puzzle

Keep rolling a 10-sided die to build a snowman. A 1 topples it. Choose the height at which you stop. The tallest of three standing snowmen wins.

## What the room did

The win rate was almost flat from 25 to 62, with small peaks near 28 and 46. The best target was 46 at 30.7%.

![The Snowman Contest](../../charts/day-15.png)

## Analysis

Stopping at 19 topples 32% of the time and stopping at 46 topples 57% of the time, but a safe small snowman loses to anyone who stands.

## What I should have improved

19 won 28.7%, only two points behind the best, and that was enough to fall to the bottom quarter. On a plateau, everyone in the middle is nearly tied and the edges pay for it. It was the safe choice in a game that rewards only the tallest.

## Takeaway

> On a flat curve, stay off the edges. Small differences decide the ranking.

Run `python3 analysis.py` to reproduce the numbers from the room's published data.
