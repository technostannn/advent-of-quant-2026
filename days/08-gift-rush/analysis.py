"""Day 8: candy per share on every pile at the final counts."""
size = dict(A=5000, B=4000, C=3000, D=2500, E=2000, F=1500, G=1000, S=4500, T=6000)
shares = dict(A=102, B=121, C=120, D=138, E=116, F=81, G=38, S=78, T=126)
per = {k: size[k] / shares[k] for k in size}
print({k: round(v, 1) for k, v in sorted(per.items(), key=lambda t: -t[1])})
print("Sack: 68 of 460 players =", f"{100 * 68 / 460:.1f}%, so it held 4,500")
guess = lambda g: max(0, 20 - abs(g - 68) // 5)
print("mine, D + T, guess 80:", round(per["D"] + per["T"] + guess(80), 1))
print("double G, guess 68   :", round(2 * per["G"] + 25 + guess(68), 1), "(F and G were the least shared, so +25)")
print("double S, guess 68   :", round(2 * per["S"] + guess(68), 1))
