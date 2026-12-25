"""Day 11: exact expected cookies for joining the room at each guess (N = sum of 10 dice)."""
counts = [0,0,0,0,0,0,0,0,0,1,1,1,0,0,2,0,8,4,8,7,6,17,19,10,15,16,21,36,56,46,15,32,16,28,14,8,4,6,5,2,1,2,0,0,0,0,1,0,0,0,0]
crowd = {g: c for g, c in zip(range(10, 61), counts)}
dist = {0: 1.0}
for _ in range(10):
    new = {}
    for s, p in dist.items():
        for f in range(1, 7):
            new[s + f] = new.get(s + f, 0) + p / 6
    dist = new

def value(g, extra=1):
    """Cookies over 10,000 jars at guess g, with `extra` new players joining it."""
    total = 0
    for n, p in dist.items():
        if n >= g and not any(crowd[h] for h in range(g + 1, n + 1)):
            total += p * n / (crowd[g] + extra)
    return 10000 * total

v = {g: value(g) for g in crowd}
print("best guesses to join:", [(g, round(v[g])) for g in sorted(v, key=lambda g: -v[g])[:6]])
print("players already there: mine, 44:", round(value(44, 0)), "| most popular, 38:", round(value(38, 0)))
