"""Day 2: Colonel Blotto. Play my split against the room's most common splits."""
points = [1, 2, 3, 5, 8, 13, 21]
mine = (0, 0, 2, 2, 23, 0, 73)
common = {(0,0,0,0,0,0,100): 8, (0,0,0,1,31,1,67): 8, (0,0,0,0,26,0,74): 4, (6,8,10,13,16,21,26): 4, (1,2,3,10,16,26,42): 3}

def match(a, b):
    d = sum(p * ((x > y) - (x < y)) for p, x, y in zip(points, a, b))
    return "win" if d > 0 else "loss" if d < 0 else "draw"

for b, n in common.items():
    print(n, "players with", b, "->", match(mine, b))
print("Asia (21) + North America (8) = 29 of 53 points, enough to win with two regions.")
print("The best actual score in the room was 81.5% of matches. Mine was 63.9%.")
