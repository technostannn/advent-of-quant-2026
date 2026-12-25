# Bonus 1: The maximum game

*397 bots.*

**My bot:** [strategy.py](strategy.py). A step table: never below 79, rising to 90 for the top signals.

## The puzzle

Ten players each get a private signal from 1 to 100. The prize is worth the highest signal in the room, and the highest bid wins and pays itself.

## What the room did

The three best bots bid 68 to 76 on low signals and 90 to 92 on high ones. The room's average bid was far lower on low signals.

## Analysis

My table was fitted to a room I had guessed, and that room was tougher than the real one. On low signals I paid 79 or more when less would have won.

## What I should have improved

Shade the low end. A table with 22 fitted numbers also looked precise without being any more right.

## Takeaway

> Fit to the game first and to a guessed crowd second.

Run `python3 analysis.py` to reproduce the numbers.
