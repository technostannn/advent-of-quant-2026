# Bonus 3: The Gift Tag Bluff

*304 bots.*

**My bot:** [strategy.py](strategy.py). Raise by 1 until a limit that depends on the tag, with a limit of 89 for all middle tags.

## The puzzle

Two players raise each other for a prize worth the higher of their two secret tags. Whoever calls sells the prize at the last bid.

## What the room did

Bots that stopped near fair value, or a little past it, did best. The winner was a single line: stop at 55 + 0.45 times the tag.

## Analysis

The prize is worth 62.8 on average with a tag of 50, and my bot kept raising to 89. It was built to bluff, and other bots called.

## What I should have improved

Follow fair value and add a small margin. The jumps in my table (51 at one tag, 69 at the next, then 89) were noise from fitting to a guessed room.

## Takeaway

> If a one-line rule and a complicated table disagree, make the table explain itself.

Run `python3 analysis.py` to reproduce the numbers.
