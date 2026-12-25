def strategy(rnd, hist, u):
    p = [193, 179, 163, 144, 122, 95, 64, 32, 8]
    w = []
    total = 0
    won = 0
    for k in range(1, 10):
        x = p[k - 1]
        if rnd > 1 and k < len(hist):
            if hist[k] < 1:
                x = 0
            elif hist[k] == 1 and won == 0:
                won = k
                x = x * 0.35
        w = w + [x]
        total = total + x
    if total == 0:
        w = p
        total = 1000
    r = u * total
    for k in range(9):
        r = r - w[k]
        if r < 0:
            return k + 1
    return 4
