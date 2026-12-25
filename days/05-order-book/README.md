# Day 5: Santa's Order Book

*Market making. 443 players.*

**My answer:** `20,20,0,0 / 2,2,10,10 / 2,2,10,10`

## The puzzle

Market making on the sum of six 8-sided dice. You see 1, 2 or 3 of the dice, and choose how far to quote from fair value and how much size to show in each case.

## What the room did

The room converged on one shape: don't trade when you see 1 die, quote full size when you see 2 or 3. The best plan was the same shape with tighter quotes: 1.5 either side with 2 dice and 1 either side with 3.

## Analysis

Seeing one die means the people trading against you know more, so staying out is right. Seeing three means you are the informed one, so you want as many fills as possible.

## What I should have improved

I quoted 2 either side even with the best information. That gave up volume to players quoting 1.5 or 1. The adverse selection I was protecting against mostly falls on the people who see less.

## Takeaway

> Your spread should shrink as your information gets better.
