# Bonus 2: The Snowball Truce

*330 bots.*

**My bot:** [strategy.py](strategy.py). Tit for tat that keeps track of who is really at fault.  
**Rank:** 1 of 330

## The puzzle

A 50-round prisoner's dilemma where 5% of moves are flipped by mistake. One bot plays everyone.

## What the room did

Tit-for-tat bots averaged 2.73 candy canes a round and always-throw bots 1.52. Mine won with 2.82.

## Analysis

The bot rebuilds the whole match on every call. If its own throw was a slip, it accepts one hit back without starting a feud. It gives up on opponents who keep throwing without cause, tests forgiving opponents now and then, and stops cooperating for the last three rounds.

## What I should have improved

It is weaker against grudgers, which never forgive the first slip. There were only ten of them.

## Takeaway

> In a noisy game, keep track of blame, not only of the last move.

Run `python3 analysis.py` to reproduce the numbers.
