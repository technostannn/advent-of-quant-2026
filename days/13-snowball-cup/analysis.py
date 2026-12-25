"""Day 13: how the crowd's bets changed strengths, and how lucky a maximum score was."""
import random
teams = [(20,29.96,.89),(17,26.36,.60),(15,8.77,.47),(14,13.31,.47),(12,12.87,.44),(11,1.07,1.98),(10,2.77,.55),(9,1.15,.76),(8,.94,.55),(7,.94,.68),(6,.18,1.51),(5,.21,7.65),(4,.52,9.39),(4,.29,3.08),(3,.34,13.05),(2,.34,57.93)]
s = [b * (1 + 2 * l / 100) / (1 + 2 * k / 100) for b, k, l in teams]
first = [(0,11),(8,7),(1,12),(6,10),(4,14),(13,9),(2,5),(3,15)]
rng, N, tot, full = random.Random(1), 200000, [0] * 16, 0
for _ in range(N):
    wins, cur = [0] * 16, [t for m in first for t in m]
    while len(cur) > 1:
        nxt = []
        for a, b in zip(cur[::2], cur[1::2]):
            w = a if rng.random() < s[a] ** 2 / (s[a] ** 2 + s[b] ** 2) else b
            wins[w] += 1
            nxt.append(w)
        cur = nxt
    pts = [(0, 1, 3, 7, 15)[w] for w in wins]
    tot = [x + y for x, y in zip(tot, pts)]
    full += pts[0] - pts[15] >= 7
for i in (0, 1, 5, 15):
    print(f"team {i + 1:2d}: strength {teams[i][0]} -> {s[i]:.2f}, average points {tot[i] / N:.2f}")
print(f"backing team 1 and laying team 16 scores 70 or more in {100 * full / N:.0f}% of cups")
