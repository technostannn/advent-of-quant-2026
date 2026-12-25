"""Day 10: expected payout of each withdrawal day over every possible hidden limit X = 30..70."""
planned = [2,1,6,1,15,29,37,51,60,54,51,29,11,16,18,7,10,8,1,3,0,1,2,7]
n = sum(planned)
cum = [100 * sum(planned[:d + 1]) / n for d in range(24)]
collapse = lambda x: next(d + 1 for d in range(24) if cum[d] > x)

def payout(day, x):
    c = collapse(x)
    full = 100 + 20 * (day - 1)
    return full if day < c else full / 2 if day == c else 0

print("collapse day at the real X = 52:", collapse(52))
ev = {d: sum(payout(d, x) for x in range(30, 71)) / 41 for d in range(1, 25)}
for d in sorted(ev, key=lambda d: -ev[d])[:6]:
    print(f"withdraw day {d:2d}: average payout {ev[d]:.0f}, payout at X = 52: {payout(d, 52):.0f}")
