"""Bonus 1: the winner's curse in reverse. Fair value of the prize given my signal and that I won."""
prize = lambda x: sum(v * ((min(v, 100) / 100) ** 9 - ((v - 1) / 100) ** 9) for v in range(x + 1, 101)) + x * (x / 100) ** 9
print("signal  E[highest signal in the room | mine]")
for x in (10, 50, 75, 90, 100):
    print(f"{x:6d}  {prize(x):.1f}")
print("Even a signal of 1 says the prize is worth about 90, so low signals must bid high too.")
print("The winner bid 68 on low signals and 92 at the top. Mine never bid below 79, so I overpaid when the room was cheap.")
