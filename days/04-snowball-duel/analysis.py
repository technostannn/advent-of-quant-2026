"""Day 4: silent duel. Score every step against the room's published histogram."""
steps = [2,0,0,0,0,0,0,0,2,1,0,0,0,0,0,0,0,0,0,1,0,0,0,0,1,0,0,0,1,1,1,1,4,7,1,5,3,2,12,17,24,28,25,39,17,11,12,21,23,8,6,5,2,7,8,5,10,5,15,8,5,2,3,15,11,6,13,3,8,5,17,1,4,1,4,0,0,1,3,1,0,1,2,5,0,2,3,5,6,2,1,3,3,6,7,4,4,5,5,14]

def score(a, b):
    """Win chance minus loss chance for throwing at a against b."""
    if a == b:
        return 0.0
    if a < b:
        return a / 100 - (1 - a / 100) * b / 100
    return -score(b, a)

total = {a: sum(c * score(a, b + 1) for b, c in enumerate(steps)) for a in range(1, 101)}
rank = sorted(total, key=lambda a: -total[a])
print("best steps vs this room:", [(a, round(total[a], 1)) for a in rank[:6]])
for a in (44, 59, 63):
    below = sum(c for b, c in enumerate(steps) if total[b + 1] < total[a] - 1e-9)
    tie = sum(c for b, c in enumerate(steps) if abs(total[b + 1] - total[a]) < 1e-9) - (1 if steps[a - 1] else 0)
    print(f"step {a}: beats {100 * (below + tie / 2) / (sum(steps) - 1):.1f}% of the room")
