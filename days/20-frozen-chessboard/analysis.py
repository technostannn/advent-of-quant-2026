"""Day 20: rebuild every square's crowd from the room's published counts."""
counts = [4,8,2,7,0,14,16,8,1,4,13,14,1,0,0,4,22,0,1,0,2,1,12,8,0,0,1,2,1,2,7,10,3,12,0,20,0,1,0,4,9,9,0,0,1,1,19,0,2,1,6,4,17,0,1,0,20,3,0,0,1,6,4,19]
blocked = {4, 14, 19, 24, 34, 38, 42, 47, 55, 58}  # a1 = 0, b1 = 1, ..., h8 = 63
name = lambda s: "abcdefgh"[s % 8] + str(s // 8 + 1)

def sight(s):
    seen = []
    for dx in (-1, 0, 1):
        for dy in (-1, 0, 1):
            x, y = s % 8 + dx, s // 8 + dy
            while (dx or dy) and 0 <= x < 8 and 0 <= y < 8 and y * 8 + x not in blocked:
                seen.append(y * 8 + x)
                x, y = x + dx, y + dy
    return seen

crowd = {s: 3 * (counts[s] - 1) + sum(counts[t] for t in sight(s)) for s in range(64) if s not in blocked and counts[s]}
best = sorted(crowd, key=crowd.get)[:6]
print("quietest occupied squares:", [(name(s), crowd[s]) for s in best])
d1 = 3
for label, bonus in (("my 9:05 PM answer", 1.486), ("the same square at 11 PM", 1.167), ("at midnight", 1.0)):
    print(f"d1, {label}: {100 / crowd[d1] * bonus:.3f}")
