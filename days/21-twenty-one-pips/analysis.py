"""Day 21: every way to paint 21 pips, scored against the most popular dice in the room."""
popular = {(7,6,6,1,1,0): 40, (7,6,6,2,0,0): 27, (6,6,6,3,0,0): 20, (7,6,5,3,0,0): 14, (6,5,5,3,2,0): 14}

def dice(left=21, faces=6, cap=21):
    if faces == 1:
        if left <= cap:
            yield (left,)
        return
    for f in range(min(left, cap), -1, -1):
        for rest in dice(left - f, faces - 1, f):
            yield (f,) + rest

def result(a, b):
    d = sum((x > y) - (x < y) for x in a for y in b)
    return 1 if d > 0 else .5 if d == 0 else 0

allDice = list(dice())
print(len(allDice), "different dice")
rate = {a: sum(c * result(a, b) for b, c in popular.items()) / sum(popular.values()) for a in allDice}
print("win rate against the five most popular dice only:")
for a in ((7,7,3,3,1,0), (7,6,4,2,1,1), (7,6,6,1,1,0), (6,5,4,3,2,1)):
    print(a, f"{100 * rate[a]:.0f}%")
