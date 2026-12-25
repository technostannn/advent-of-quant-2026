"""Day 15: exact chance of toppling, and of reaching each target height."""
def reach(target):
    alive = {0: 1.0}
    done, topple = {}, 0.0
    while alive:
        new = {}
        for h, p in alive.items():
            topple += p / 10
            for r in range(2, 11):
                d = done if h + r >= target else new
                d[h + r] = d.get(h + r, 0) + p / 10
        alive = new
    return done, topple

for t in (10, 19, 28, 37, 46, 57, 80):
    done, topple = reach(t)
    avg = sum(h * p for h, p in done.items()) / (1 - topple)
    print(f"target {t:2d}: topples {100 * topple:4.1f}%, average height when standing {avg:.1f}")
