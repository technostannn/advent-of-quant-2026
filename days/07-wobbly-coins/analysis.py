"""Day 7: Bayesian interval for a coin after k heads in n flips, with a two-band prior."""
grid = [i / 1000 for i in range(1001)]
in_bands = lambda h: 1.0 if .25 <= h <= .35 or .65 <= h <= .75 else 0.0
flat = lambda h: 1.0

def best_interval(heads, flips, prior):
    w = [prior(h) * h ** heads * (1 - h) ** (flips - heads) for h in grid]
    tot = sum(w)
    cum, c = [], 0
    for x in w:
        c += x / tot
        cum.append(c)
    # each point of width costs 1 and each point of miss costs 10, so cut 10% off both tails
    return next(h for h, c in zip(grid, cum) if c >= .1), next(h for h, c in zip(grid, cum) if c >= .9)

for name, prior in (("flat prior", flat), ("true two-band prior", in_bands)):
    lo, hi = best_interval(5, 6, prior)
    miss = max(lo - .65039, .65039 - hi, 0)
    print(f"{name}: [{lo:.2f}, {hi:.2f}] scores {100 - 100 * (hi - lo + 10 * miss):.0f} on my coin (H = 0.650)")
print("submitted: [0.54, 0.91] scored 63, minus $9.97 for six flips = 53.0")
