"""Day 23: enumerate every legal 8-turn plan and play it against the popular ones."""
from itertools import product
popular = {"MDDTMDTM": 51, "MDDTMTMT": 35, "MDTMDTMT": 24, "MMDTTMDT": 14, "MDTMTMDT": 13}

def legal(p):
    balls = 0
    for m in p:
        balls += (m == "M") - (m == "T")
        if balls < 0:
            return False
    return p.count("D") <= 3

def fight(a, b):
    for x, y in zip(a, b):
        if x == "T" and y == "M":
            return 1
        if y == "T" and x == "M":
            return 0
    return .5

plans = ["".join(p) for p in product("MTD", repeat=8) if legal(p)]
print(len(plans), "legal plans")
rate = lambda a: 100 * sum(c * fight(a, b) for b, c in popular.items()) / sum(popular.values())
print("win rate against the five most popular plans only:")
for p in ("MMDTTMTD", "MMDTTMDT", "MDDTMDTM", "MDTMDTMT"):
    print(p, f"{rate(p):.0f}%")
