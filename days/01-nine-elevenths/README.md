# Day 1: Nine elevenths

*Beauty contest. 634 players.*

**My answer:** none, I missed this day. This is a post-mortem only.

## The puzzle

Pick a number from 0 to 100. The target is 9/11 of the average pick, and the closest pick scores most.

## What the room did

The average was 21.7, so the target was **17.8**. The most common single answer was 0 (52 players), then 20, 22, 18 and 25.

![Nine elevenths](../../charts/day-01.png)

## Analysis

0 is the only Nash equilibrium, because everyone can keep undercutting. Real rooms stop early. Starting from 50 and applying 9/11 again and again gives 40.9, 33.5, 27.4, 22.4, 18.3, so the winning pick was about five steps of reasoning.

## What I would do

I didn't enter this day. The post-mortem is that solving for the equilibrium is not the job: the job is guessing how many steps the room will take.

## Takeaway

> Equilibrium tells you where a crowd is heading, not where it is tonight.

Run `python3 analysis.py` to reproduce the numbers from the room's published data.
