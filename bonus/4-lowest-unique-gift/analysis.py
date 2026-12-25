"""Bonus 4: why always picking 3 won. Exact win chance of each pick against independent picks from the room's average mix."""
from math import comb
mix = [.1707, .1583, .1338, .1773, .1369] + [.1974 / 5] * 5 + [.0257]  # 1..5, 6-10, 11+
others = 14

def win(pick):
    """Nobody else on `pick`, and no lower number held by exactly one rival."""
    lower, own = mix[:pick - 1], mix[pick - 1]
    ways = {others: 1.0}  # rivals left to place -> probability weight, never placing exactly one
    for p in lower:
        new = {}
        for left, w in ways.items():
            for c in range(left + 1):
                if c != 1:
                    new[left - c] = new.get(left - c, 0) + w * comb(left, c) * p ** c
        ways = new
    rest = 1 - sum(lower) - own
    return sum(w * rest ** left for left, w in ways.items())

for k in range(1, 6):  # 6 to 10 were published only as one lump, so stop at 5
    print(f"always {k}: wins {100 * win(k):.1f}% of rounds")
print("real result: always 3 won 8.5%, mine won 6.5%, the median bot 6.2%")
