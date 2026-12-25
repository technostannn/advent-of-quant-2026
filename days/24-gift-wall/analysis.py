"""Day 24: predicted versus real cutoffs, and the best 100 coins in hindsight."""
real = [1,3,5,7,9,10,16,16,19,15,22,21,31,27,31,33,35,37,30,25]
pred = [1,3,5,9,12,13,16,17,21,23,23,27,31,30,29,37,39,43,43,39]
print("gift worth predicted real error")
for g, (p, r) in enumerate(zip(pred, real), 1):
    print(f"{g:4d} {5 * g:5d} {p:9d} {r:4d} {p - r:+5d}")
print(f"average miss {sum(abs(p - r) for p, r in zip(pred, real)) / 20:.1f} coins")
best = {0: (0, [])}  # coins spent -> (profit, bids); one coin above each cutoff always wins
for g, c in enumerate(real, 1):
    for s, (v, b) in list(best.items()):
        t = s + c + 1
        if t <= 100 and v + 5 * g - c - 1 > best.get(t, (-1,))[0]:
            best[t] = (v + 5 * g - c - 1, b + [(g, c + 1)])
v, bids = max(best.values())
print(f"best in hindsight: {100 + v} coins with {bids}")
mine = {1: 2, 2: 4, 3: 7, 4: 11, 7: 19, 8: 20, 15: 37}
print("mine:", 100 + sum(5 * g - b for g, b in mine.items() if b > real[g - 1]), "coins, all", len(mine), "bids won")
