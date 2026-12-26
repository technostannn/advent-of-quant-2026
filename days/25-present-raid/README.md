# Day 25: The Present Raid

*Route racing. 278 players.*

**My answer:** B12, up the left side to A3, round B1 and C1, then across the middle to the shed at G7  
**Rank:** 53 of 278

## The puzzle

Draw a route of up to 32 steps through a town of 78 houses, ending at the shed. Every group of three players races, and each house pays whoever reaches it first.

## What the room did

The largest haul on the map is 102 presents, but only if nobody else is playing. The median player made 57.91 per race. The winner made 65.15 from L2, along the top row and down the left. Mine made 62.24.

![The Present Raid](../../charts/day-25.png)

## Analysis

I collected routes from AI assistants, mixed them into a simulated room, and searched for the route that scored best over many versions of it. It predicted that 15 to 20% of the room would start bottom-left, and 18% did.

## What I should have improved

Two of my finalists, starting at K2 and L2, followed almost the winning route. I dropped the K2 one because a friend's route ran one step ahead of it and I let that stand for a whole group of players. My AI sample also misled me: 9 of its 22 deeper answers started bottom-right, while only 16% of the real room did.

## Takeaway

> One rival you know about is not a crowd.

Run `python3 analysis.py` to reproduce the numbers from the room's published data.
