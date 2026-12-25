"""Day 6: congestion thresholds. Payout of any portfolio at the final ownership shares."""
own = dict(bonds=.2145, reindeer=.0589, toys=.2599, snow=.2070, insurance=.2597)
melt = own["snow"] > .20
mult = dict(bonds=1.5, reindeer=2 if own["reindeer"] > .40 else 1, toys=.5 if own["toys"] > .25 else 3,
            snow=0 if melt else 5, insurance=0 if not melt else (2 if own["insurance"] > .15 else 4))
print("multipliers:", mult)
for name, p in {"mine 35 toys / 65 insurance": dict(toys=35, insurance=65), "all insurance": dict(insurance=100), "all bonds": dict(bonds=100), "all snow": dict(snow=100)}.items():
    print(f"{name:30s} {sum(v * mult[k] for k, v in p.items()):.1f} coins")
print(f"snow melted by {100 * (own['snow'] - .20):.1f} points of ownership, toys overran by {100 * (own['toys'] - .25):.1f}")
