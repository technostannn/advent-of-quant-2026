"""Day 25: check both routes on the map, race them, and show where the room started."""
MAP = """. 5 5 4 . . 3 3 5 5 . .
4 . 4 . 3 T 3 2 . 4 4 4
5 3 T . 3 2 2 3 2 . T 5
4 . . 3 1 . 1 1 3 3 . 3
4 . 2 1 P P . 2 . 3 . .
3 2 3 . P S S . . . . 3
2 2 3 . 1 S S 1 2 T 3 .
4 T . 2 . 1 2 . 2 2 3 .
. 4 3 2 . . 3 . 4 P P 4
5 4 3 T 3 . 3 . 4 P 4 .
. . 3 . 2 . . T 5 . . 5
. 5 5 4 . 3 . 4 5 . . 5"""
G = [r.split() for r in MAP.split("\n")]
starts = [4,12,10,9,0,0,2,6,16,8,0,0,21,0,4,0,0,0,0,0,0,6,4,7,22,1,0,0,2,0,0,1,0,0,0,25,5,0,0,0,0,0,0,0,0,0,0,6,4,0,0,0,0,0,0,0,0,0,0,2,1,0,0,0,0,3,0,0,0,0,0,0,0,0,0,0,0,3,3,0,0,0,0,0,1,0,0,0,0,0,0,0,1,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,16,5,2,0,0,0,1,0,4,0,0,0,0,0,0,0,0,0,0,0,6,0,0,1,0,15,5,3,0,0,0,7,19,0,1,2]
name = lambda x, y: "ABCDEFGHIJKL"[x] + str(y + 1)

def route(start, moves):
    x, y = "ABCDEFGHIJKL".index(start[0]), int(start[1:]) - 1
    path = [(x, y)]
    for m in moves:
        x, y = x + (m == "E") - (m == "W"), y + (m == "S") - (m == "N")
        path.append((x, y))
    assert len(set(path)) == len(path) <= 33 and G[path[-1][1]][path[-1][0]] == "S"
    assert all(G[b][a] not in "TP" for a, b in path)
    return path

value = lambda c: int(G[c[1]][c[0]]) if G[c[1]][c[0]].isdigit() else 0
mine = route("B12", "ENNWWNNNNNNNENNESEESEEEESESWWSSW")
best = route("L2", "WWNWWWSSWWNWNWSWWSSSSEESSSENEEEN")

for label, r in (("mine", mine), ("winner", best)):
    print(f"{label:7s} passes {sum(map(value, r))} presents:", " ".join(name(*c) for c in r))

when = lambda r, c: r.index(c) if c in r else 99
a = b = 0
for c in set(mine) | set(best):
    s, t = when(mine, c), when(best, c)
    a += value(c) * (1 if s < t else .5 if s == t else 0)
    b += value(c) * (1 if t < s else .5 if s == t else 0)
print(f"one on one: mine keeps {a}, winner keeps {b}")

order = sorted(range(144), key=lambda i: -starts[i])
print("busiest starts:", [(name(i % 12, i // 12), starts[i]) for i in order[:8]])
corner = {}
for i, n in enumerate(starts):
    k = ("top" if i // 12 < 6 else "bottom") + "-" + ("left" if i % 12 < 6 else "right")
    corner[k] = corner.get(k, 0) + n
print("starts by corner:", {k: f"{100 * v / sum(starts):.0f}%" for k, v in corner.items()})
