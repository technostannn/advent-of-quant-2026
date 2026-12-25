# Day 4: Snowball duel

*Timing game. 522 players.*

**My answer:** `59`

## The puzzle

A silent duel. A throw at step n hits with probability n%. You each have one throw, and you never learn that the other one missed. Pick your step.

## What the room did

The room piled up at 39 to 49, with 44 the most common. The best step was **63**.

![Snowball duel](../../charts/day-04.png)

## Analysis

Going just before someone is good. Going long after them is also good, because they usually miss and then you throw at a much higher chance. With most of the room at 39 to 49, there were two good places: 40 to 41, just in front of the pile, and 57 to 63, well behind it.

## What I should have improved

59 was the right idea in the wrong spot. Fourteen other players were on 59 too and more sat just before it. Four steps later, 63 beat 99.8% of the room, against 78% for 59.

## Takeaway

> Being in the right region is half of it. The exact number matters when small groups sit next to you.

Run `python3 analysis.py` to reproduce the numbers from the room's published data.
