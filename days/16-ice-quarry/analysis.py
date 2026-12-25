"""Day 16: score plans against the room's published dig counts and thief tickets."""
from itertools import combinations
diggers = [20,25,52,76,92,113,132,155,195,121,170,143,189,193,194,236,227,219,228]
tickets, pool = 1663, 38
gem = {n + 1: (n + 1) / c for n, c in enumerate(diggers)}
print("sparkles per digger:", {g: round(v, 3) for g, v in gem.items()})
plan = lambda gems, t=0: .8 * sum(gem[g] for g in gems) + pool * t / tickets
mine = [19,18,17,16,15,14,13,9,8,7]
print(f"mine {plan(mine):.4f} | top ten gems {plan(range(10, 20)):.4f} | all thieves (25 tickets) {plan([], 25):.4f}")
best = sorted(gem, key=lambda g: -gem[g])[:10]
print("best ten gems in hindsight:", sorted(best, reverse=True), f"{plan(best):.4f} (before adding your own dig)")
