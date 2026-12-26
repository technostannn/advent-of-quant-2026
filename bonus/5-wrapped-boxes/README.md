# Bonus 5: Santa's Wrapped Boxes

*245 bots.*

**My bot:** [strategy.py](strategy.py). It predicts the other bidder's next bid and prices each box against the coins both sides have left.  
**Rank:** 9 of 245

## The puzzle

Two bidders, 2,525 coins each, and 100 sealed boxes worth 1 to 100. The higher bid pays and opens the box. Whoever won the last box sees inside the next one first.

## What the room did

186 bots reacted to the other side's bids and averaged 2,604 candy canes a game. The 52 that bid from the peeked value alone averaged 1,973. Mine made 3,059, and the winner 3,121.

## Analysis

The bot keeps separate histories for boxes where the opponent could peek and boxes where they could not. It scores six simple ways of predicting the next bid, trusts the ones that have been working, and picks the bid with the best value after charging for the coins spent. I tuned it against copies of what AI assistants write for this puzzle and a set of simple bidders.

## What I should have improved

The gap to first was 2%. The top three also reacted to bids, so the difference was tuning.

## Takeaway

> A bot that learns its opponent travels better than one tuned to a guess about the room.

Run `python3 analysis.py` to race it against a few simple bidders.
