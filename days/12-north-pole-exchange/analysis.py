"""Day 12: every arbitrage loop from Candy, alone and with the room's crowding."""
from itertools import permutations
q = dict(CT=.3984, CB=1.2202, CS=.6111, TC=2.5522, TB=3.2266, TS=1.5751, BC=.8332, BT=.3150, BS=.4960, SC=1.6598, ST=.6388, SB=2.0241)
share = dict(CTC=1.48, CTBC=35.57, CTBSC=11.63, CTSC=5.38, CTSBC=6.42, CBC=1.8, CBTC=1.31, CBTSC=9.71, CBSC=1.32, CBSTC=.67, CSC=3.2, CSTC=.92, CSTBC=14.22, CSBC=2.82, CSBTC=3.54)
use = {k: sum(s for l, s in share.items() if k in l) for k in q}
loops = ["C" + "".join(p) + "C" for r in (1, 2, 3) for p in permutations("TBS", r)]

def rate(loop, crowded):
    out = 1.0
    for a, b in zip(loop, loop[1:]):
        out *= q[a + b] * (.9997 ** (use[a + b] - use[b + a] / 2) if crowded else 1)
    return out

for l in sorted(loops, key=lambda l: -rate(l, True))[:6]:
    print(f"{l:6s} alone {rate(l, False):.4f}  crowded {rate(l, True):.4f}")
print(f"my 50/50 split: {50 * rate('CTBC', True) + 50 * rate('CTSBC', True):.2f} candy | all in on CTBC: {100 * rate('CTBC', True):.2f}")
