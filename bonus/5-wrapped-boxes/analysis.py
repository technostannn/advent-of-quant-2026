"""Bonus 5: the submitted bot against a few simple bidders."""
import random
from strategy import strategy as mine

def reads(p, c, bids, o):                      # beat the average of their last five bids
    last = [t for _, t in bids[-5:]] or [35]
    return min(c, int(sum(last) / len(last)) + 1)

bots = {
    "bids 25 every time": lambda p, c, bids, o: min(c, 25),
    "spreads its coins evenly": lambda p, c, bids, o: c // max(1, 100 - len(bids)),
    "bids half of what it sees": lambda p, c, bids, o: min(c, p // 2 if p else 25),
    "one above their last bid": lambda p, c, bids, o: min(c, bids[-1][1] + 1 if bids else 30),
    "one above their recent average": reads,
}

def game(f, g, boxes):
    coins, got, bids, seen, last = [2525, 2525], [0, 0], [[], []], [[], []], -1
    for v in boxes:
        b = [max(0, min(coins[i], int(h(v if last == i else 0, coins[i], bids[i], seen[i])))) for i, h in enumerate((f, g))]
        last = -1 if b[0] == b[1] else int(b[1] > b[0])
        if last >= 0:
            coins[last] -= b[last]; got[last] += v; seen[last].append(v)
        bids[0].append([b[0], b[1]]); bids[1].append([b[1], b[0]])
    return got

rng = random.Random(5)
print(f"{'opponent':32s} mine  theirs  (candy canes per game, 5050 in total)")
for name, g in bots.items():
    N = 20
    r = [game(mine, g, rng.sample(range(1, 101), 100)) for _ in range(N)]
    print(f"{name:32s} {sum(x[0] for x in r) / N:4.0f} {sum(x[1] for x in r) / N:7.0f}")
