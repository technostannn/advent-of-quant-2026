# Day 11: The Cookie Jar

*Gap hunting. 408 players.*

**My answer:** `44`

## The puzzle

Ten dice fill a jar. The highest guess that does not exceed the total takes it, shared with everyone on the same guess. 10,000 jars.

## What the room did

The crowd sat just above the average of 35: 38, 39 and 37 were the top three picks. Nobody chose 25, the best guess available. The winners were the two players on 24.

![The Cookie Jar](../../charts/day-11.png)

## Analysis

A guess wins only when the total lands between it and the next guess above that someone else made. High guesses are crowded and need a lucky roll. A lone player on 25 would have kept every jar of exactly 25 to themselves, worth 3,437 cookies against about 430 for the popular 38.

## What I should have improved

44 needs a total of 44 or more, which is rare, and 13 others shared it. The useful question was not only where the total falls, but which numbers other players would leave empty.

## Takeaway

> In games with a highest-that-fits rule, the gap above you is worth more than the odds of the number itself.

Run `python3 analysis.py` to reproduce the numbers from the room's published data.
