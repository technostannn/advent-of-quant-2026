"""Day 18: value of every stall position against the room's published stalls (parade came)."""
cocoa = [0,2,2,0,1,0,1,1,0,0,0,1,0,1,0,0,3,2,1,1,0,1,1,1,1,1,3,3,1,0,2,2,0,3,2,0,2,0,0,0,1,1,1,0,1,2,0,0,0,0,0,0,0,3,1,0,1,1,0,0,1,0,3,5,2,1,1,3,0,3,0,2,6,4,1,3,2,3,3,1,0,0,2,1,1,3,1,0,1,2,2,6,5,6,1,1,1,3,1,0]
cookie = [1,1,2,2,0,2,0,1,2,0,2,0,1,2,2,4,1,1,2,0,0,1,1,0,3,3,4,6,0,1,0,1,1,5,2,0,1,2,0,1,2,0,0,1,1,2,0,2,1,0,0,0,0,2,1,0,0,2,1,0,3,4,8,1,1,2,7,2,2,7,3,4,4,6,2,0,4,3,5,3,0,0,0,2,1,4,1,1,0,0,1,6,2,5,0,1,0,0,1,0]

def income(stalls, pos, coins, parade=True):
    """Coins for one stall already standing at pos."""
    total = 0
    for x in range(1, 101):
        near = min(abs(x - p) for p in range(1, 101) if stalls[p - 1])
        if near > 2:
            continue  # these customers order delivery
        if abs(x - pos) == near:
            sharing = sum(stalls[p - 1] for p in (x - near, x + near) if 1 <= p <= 100) if near else stalls[x - 1]
            total += coins * (3 if parade and 61 <= x <= 80 else 1) / sharing
    return total

print("mine, cookies at 65:", income(cookie, 65, 36), "with the parade,", income(cookie, 65, 36, False), "without")
print("winner, cocoa at 61:", income(cocoa, 61, 30), "with the parade,", income(cocoa, 61, 30, False), "without")
rows = sorted(((income(s, p, c), name, p) for s, c, name in ((cocoa, 30, "cocoa"), (cookie, 36, "cookies")) for p in range(1, 101) if s[p - 1]), reverse=True)
print("best stalls:", [(name, p, round(v, 1)) for v, name, p in rows[:5]])
