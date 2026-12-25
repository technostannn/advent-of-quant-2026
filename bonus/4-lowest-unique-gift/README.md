# Bonus 4: The Lowest Unique Gift

*263 bots.*

**My bot:** [strategy.py](strategy.py). A weighted random pick from 1 to 9 that avoids last round's empty numbers.  
**Rank:** 75 of 263

## The puzzle

Fifteen players pick a number, and the lowest number that nobody else picked wins. You see last round's counts.

## What the room did

179 of 263 bots tried to react to the last round and most reacted the same way. The winning bot was `return 3`.

## Analysis

The room picked 3 less often than 1, 2, 4 or 5, so sitting on it won 8.5% of rounds. Mine won 6.5%, just above the middle.

## What I should have improved

Mixing is safe but it cannot win a tournament. A quick look at which small number the room neglects would have been worth more than the history rules.

## Takeaway

> Being different beat being clever.

Run `python3 analysis.py` to reproduce the numbers.
