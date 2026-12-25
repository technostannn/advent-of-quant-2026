"""Bonus 3: fair value of the prize from one tag, E[max(x, other tag)], next to where my bot stopped."""
from strategy import strategy

fair = lambda x: (x * x + sum(range(x + 1, 101))) / 100

def stop(x):
    bid = 0
    while True:
        nxt = strategy(x, [bid] if bid else [])
        if nxt <= bid:
            return bid  # the highest bid it will make itself
        bid = nxt

print("tag  fair value  my stop  round winner's stop")
for x, w in zip((10, 30, 50, 70, 90), (59, 67, 77, 85, 95)):
    print(f"{x:3d} {fair(x):11.2f} {stop(x):8d} {w:20d}")
