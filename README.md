# Advent of Quant 2026

My answers, code and post-mortems for [ISTC's Advent of Quant](https://advent.istc.co/): one crowd game a day in December, plus bot tournaments. Your score depends on what everyone else does, so the job each night was to predict the room and answer it.

**Final result: 4th of 1,305 players, with 1,994.1 points.** I missed Days 1 and 21, and two of the bonus rounds filled those gaps.

## Best results

| Rank | Puzzle | Type |
|---|---|---|
| **1** of 330 | [Bonus 2: The Snowball Truce](bonus/2-snowball-truce) | Bot tournament |
| **tied 1** of 389 | [Day 13: The Snowball Cup](days/13-snowball-cup) | Tournament betting |
| **3** of 317 | [Day 18: The Candy Cane Lane Christmas Market](days/18-christmas-market) | Spatial competition |
| **4** of 295 | [Day 22: The Reindeer Auction](days/22-reindeer-auction) | All-pay auction |
| **9** of 245 | [Bonus 5: Santa's Wrapped Boxes](bonus/5-wrapped-boxes) | Bot tournament |
| **15** of 420 | [Day 10: The Gingerbread Bank Run](days/10-bank-run) | Coordination |
| **16** of 540 | [Day 3: Stocking Stakes](days/03-stocking-stakes) | Poker |
| **19** of 310 | [Day 23: The Snowball Fight](days/23-snowball-fight) | Simultaneous moves |
| **20** of 382 | [Day 14: The Snow Fort Siege](days/14-snow-fort-siege) | Blotto |

## What I learned

1. **Predict the room, not the equilibrium.** The Nash answer to [Day 1](days/01-nine-elevenths) was 0 and the target was 17.8.
2. **The "overlooked" option is usually crowded.** [Day 8](days/08-gift-rush): the quiet middle pile was the busiest of all.
3. **When everyone avoids something, check its price.** [Day 24](days/24-gift-wall): the two scariest gifts were the two best bargains.
4. **Simple rules beat fitted tables.** In bonus rounds [1](bonus/1-maximum-game) and [3](bonus/3-gift-tag-bluff) I tuned to a crowd I had guessed. The two bots that adapted to each opponent came [1st](bonus/2-snowball-truce) and [9th](bonus/5-wrapped-boxes).
5. **One rival is not a crowd.** On [Day 25](days/25-present-raid) I dropped a route close to the winning one because a single friend was a step ahead of it.
6. **Look for the mechanical edge.** On [Day 9](days/09-reindeer-derby) and [Day 20](days/20-frozen-chessboard), answering early was worth more than any clever choice.

![Day 24 predictions](charts/day-24.png)

## Every puzzle

A rank is shown for top-80 finishes. The other write-ups focus on what went wrong.

| Day | Puzzle | Type | My answer | Rank |
|---|---|---|---|---|
| 1 | [Nine elevenths](days/01-nine-elevenths) | Beauty contest | missed |  |
| 2 | [Santa's Gift Delivery](days/02-gift-delivery) | Blotto | `0, 0, 2, 2, 23, 0, 73` |  |
| 3 | [Stocking Stakes](days/03-stocking-stakes) | Poker | `5, 12, 71, 90 / BSKSB / 40, 70 / FSA` | 16 of 540 |
| 4 | [Snowball duel](days/04-snowball-duel) | Timing game | `59` |  |
| 5 | [Santa's Order Book](days/05-order-book) | Market making | `20,20,0,0 / 2,2,10,10 / 2,2,10,10` |  |
| 6 | [The North Pole Commodity Exchange](days/06-commodity-exchange) | Congestion | `35 Toys, 65 Insurance` | 57 of 469 |
| 7 | [Santa's Wobbly Coins](days/07-wobbly-coins) | Bayesian estimation | `[0.54, 0.91] after 6 flips (5 heads)` | 67 of 502 |
| 8 | [The North Pole Gift Rush](days/08-gift-rush) | Congestion | `Piles D and T, sack guess 80` |  |
| 9 | [The Reindeer Derby](days/09-reindeer-derby) | Market efficiency | `35, 25, 19, 10, 11` |  |
| 10 | [The Gingerbread Bank Run](days/10-bank-run) | Coordination | `Withdraw day 9, never panic, collapse guess 11` | 15 of 420 |
| 11 | [The Cookie Jar](days/11-cookie-jar) | Gap hunting | `44` |  |
| 12 | [The North Pole Exchange](days/12-north-pole-exchange) | Arbitrage | `50 on C-T-B-C, 50 on C-T-S-B-C` | 41 of 389 |
| 13 | [The Snowball Cup](days/13-snowball-cup) | Tournament betting | `Back team 1 x10, lay team 16 x10` | tied 1 of 389 |
| 14 | [The Snow Fort Siege](days/14-snow-fort-siege) | Blotto | `3, 3, 9, 13, 16, 19, 24, 3, 31, 3` | 20 of 382 |
| 15 | [The Snowman Contest](days/15-snowman-contest) | Optimal stopping | `19` |  |
| 16 | [The Ice Quarry](days/16-ice-quarry) | Congestion | `Gems 19 to 13, 9, 8, 7, no thief tickets` |  |
| 17 | [The Reindeer Fly-Off](days/17-reindeer-fly-off) | Risk and rank | `53, then 64 / 57 / 50` |  |
| 18 | [The Candy Cane Lane Christmas Market](days/18-christmas-market) | Spatial competition | `Cookies at position 65` | 3 of 317 |
| 19 | [The Late Arrivals](days/19-late-arrivals) | Timing game | `13` | 68 of 324 |
| 20 | [The Frozen Chessboard](days/20-frozen-chessboard) | Congestion | `d1, at 9:05 PM` | 27 of 328 |
| 21 | [Twenty-One Pips](days/21-twenty-one-pips) | Non-transitive dice | missed |  |
| 22 | [The Reindeer Auction](days/22-reindeer-auction) | All-pay auction | `26` | 4 of 295 |
| 23 | [The Snowball Fight](days/23-snowball-fight) | Simultaneous moves | `MMDTTMTD` | 19 of 310 |
| 24 | [Santa's Gift Wall](days/24-gift-wall) | Multi-unit auction | `15:37, 8:20, 7:19, 4:11, 3:7, 2:4, 1:2` | 38 of 297 |
| 25 | [The Present Raid](days/25-present-raid) | Route racing | `B12, up the left side, to G7` | 53 of 278 |

| Bonus | Puzzle | Code | Rank |
|---|---|---|---|
| 1 | [The maximum game](bonus/1-maximum-game) | [strategy.py](bonus/1-maximum-game/strategy.py) |  |
| 2 | [The Snowball Truce](bonus/2-snowball-truce) | [strategy.py](bonus/2-snowball-truce/strategy.py) | 1 of 330 |
| 3 | [The Gift Tag Bluff](bonus/3-gift-tag-bluff) | [strategy.py](bonus/3-gift-tag-bluff/strategy.py) |  |
| 4 | [The Lowest Unique Gift](bonus/4-lowest-unique-gift) | [strategy.py](bonus/4-lowest-unique-gift/strategy.py) | 75 of 263 |
| 5 | [Santa's Wrapped Boxes](bonus/5-wrapped-boxes) | [strategy.py](bonus/5-wrapped-boxes/strategy.py) | 9 of 245 |

## How it's organised

- `days/` and `bonus/`: a write-up for each puzzle, most with a short `analysis.py` that rebuilds the result from the room's data. Standard library only.
- `data/rooms.json`: the room statistics behind the charts, as published by the site after each day.
- `charts/` and `tools/make_charts.py`: the charts and the script that draws them (needs matplotlib).
- `research/`: the simulation code as it was written during the contest, unpolished.

## How I used AI

AI assistants collected data, wrote and ran most of the simulations, suggested and tested strategies, and drafted these write-ups. I brought my own reads of the crowd, argued with the models, and made the final call on every answer.

The puzzles belong to ISTC and are described here in my own words. Play the originals at [advent.istc.co](https://advent.istc.co/).
