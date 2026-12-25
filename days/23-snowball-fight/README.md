# Day 23: The Snowball Fight

*Simultaneous moves. 310 players.*

**My answer:** `MMDTTMTD`  
**Rank:** 19 of 310

## The puzzle

Write 8 moves in advance: make, throw or duck, with at most 3 ducks. A throw wins if the other side is making a snowball at that moment.

## What the room did

The most popular plan was MDDTMDTM with 51 players. The best was MMDTTMDT at 72.0%. Mine won 71.2%.

## Analysis

Opening with two snowballs gives you two throws in a row at turns 4 and 5. The popular plans have to make a snowball on one of those turns and get hit.

## What I should have improved

The last two moves. Ending with a duck on turn 7 and a throw on turn 8, not the other way round, was worth another 0.8 points and first place.

## Takeaway

> Look at what the popular plan is forced to do, and be ready at that moment.

Run `python3 analysis.py` to reproduce the numbers from the room's published data.
