"""Day 9: parimutuel betting. Was any reindeer mispriced, and what was timing worth?"""
names = ["Rudolph", "Comet", "Vixen", "Cupid", "Blitzen"]
prob = [.3505, .2541, .1887, .0955, .1112]
pool = [15549.1, 11240.53, 8603.34, 4207.1, 4935.27]
pot = sum(pool)  # early chips count up to 1.05, so the pot is bigger than 43,000
for n, p, q in zip(names, prob, pool):
    print(f"{n:8s} value of one weighted chip {p * pot / q:.3f}, room put {100 * q / sum(pool):.1f}% on it")
mine = [35, 25, 19, 10, 11]
for label, k in (("9:04 PM (mine)", 1.0488), ("9:00 PM", 1.05), ("midnight", 1.0)):
    profit = sum(p * pot * c * k / q for p, q, c in zip(prob, pool, mine)) - 100
    print(f"my split placed at {label}: {profit:+.2f}")
print(f"all on Cupid at 9 PM: {prob[3] * pot * 105 / pool[3] - 100:+.2f}")
