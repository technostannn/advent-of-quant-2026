"""Day 19: Monte Carlo of the three-player steal game against the room's published arrivals."""
import random
hist = [8,5,11,20,13,17,13,12,16,8,19,22,14,10,2,17,7,8,6,3,10,1,3,3,4,10,4,3,1,4,11,3,3,4,3,2,5,2,0,2,0,1,1,2,1,0,1,1,0,1,1,0,0,0,0,0,2,1,1] + [0] * 11 + [1] + [0] * 28 + [1]
room = [a + 1 for a, c in enumerate(hist) for _ in range(c)]
rng = random.Random(19)

def contest(times):
    order = sorted(range(3), key=lambda i: (times[i], rng.random()))
    gift = [0, 0, 0]
    for pos, i in enumerate(order):
        cap = 101 - times[i]
        held = [j for j in order[:pos] if gift[j] <= cap]
        j = max(held, key=lambda j: (gift[j], rng.random())) if held else None
        if j is not None and gift[j] > (cap + 1) / 2:
            gift[i] = gift[j]
            gift[j] = rng.randint(1, 101 - times[j])
        else:
            gift[i] = rng.randint(1, cap)
    top = max(gift)
    return (gift[0] == top) / gift.count(top)

N = 200000
for a in (4, 6, 12, 13, 16, 19, 22, 30, 45):
    print(f"arrive at {a:2d}: win rate {100 * sum(contest([a] + rng.sample(room, 2)) for _ in range(N)) / N:.1f}%")
