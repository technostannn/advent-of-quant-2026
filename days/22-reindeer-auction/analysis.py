"""Day 22: all-pay auction. Net carrots of every bid against the room's published bids."""
counts = [6,6,5,8,7,2,5,2,9,3,2,17,9,6,8,1,12,3,2,3,1,6,3,6,3,0,6,0,5,1,0,3,4,0,1,1,0,0,1,1,2,0,0,2,2,2,0,0,1,1,3,4,4,5,0,1,7,4,0,2,3,8,4,2,2,6,2,6,3,2,2,4,2,2,2,0,3,2,1,4,3,4,2,4,0,1,2,1,1,0,0,1,2,0,1,0,2,1,0,6,6]
n = sum(counts)

def net(b):
    c = counts[:]
    if c[b]:
        c[b] -= 1  # you don't meet yourself
    return 100 * (sum(c[:b]) + c[b] / 2) / sum(c) - b

v = {b: net(b) for b in range(101)}
print("best bids:", [(b, round(v[b], 2)) for b in sorted(v, key=lambda b: -v[b])[:6]])
print("mine, 26:", round(v[26], 2), "| most popular, 11:", round(v[11], 2), "| 60:", round(v[60], 2))
print("In equilibrium every bid nets 0, so all of this profit came from the room bidding badly.")
