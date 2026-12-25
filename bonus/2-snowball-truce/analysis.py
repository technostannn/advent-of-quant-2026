"""Bonus 2: noisy iterated prisoner's dilemma. The winning bot against classic strategies."""
import random
from strategy import strategy as mine

PAY = {(1, 1): 3, (1, 0): 0, (0, 1): 5, (0, 0): 1}
bots = {
    "tit for tat": lambda m, t: t[-1] if t else 1,
    "forgives one throw": lambda m, t: 0 if t[-2:] == [0, 0] else 1,
    "grudger": lambda m, t: 0 if 0 in t else 1,
    "win-stay lose-shift": lambda m, t: 1 if not t or m[-1] == t[-1] else 0,
    "always keep": lambda m, t: 1,
    "always throw": lambda m, t: 0,
    "TFT, throws last 3": lambda m, t: 0 if len(m) >= 47 else (t[-1] if t else 1),
}
rng = random.Random(2)

def match(f, g):
    a, b, s = [], [], 0
    for _ in range(50):
        x, y = f(a, b), g(b, a)
        x, y = (1 - x if rng.random() < .05 else x), (1 - y if rng.random() < .05 else y)
        a, b, s = a + [x], b + [y], s + PAY[x, y]
    return s / 50

N = 600
print(f"{'opponent':22s} winning bot   tit for tat")
for name, g in bots.items():
    print(f"{name:22s} {sum(match(mine, g) for _ in range(N)) / N:11.2f} {sum(match(bots['tit for tat'], g) for _ in range(N)) / N:13.2f}")
