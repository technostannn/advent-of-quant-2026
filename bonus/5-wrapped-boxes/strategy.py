def strategy(peek, coins, bids, opened):
    n = len(bids)
    left = 100 - n
    if coins <= 0 or left <= 0:
        return 0
    foe = 2525
    side = 0
    pm = -1
    i = 100
    hist = [[], []]
    for me, th in bids:
        hist[side] += [[th, max(foe / i, 0.5), pm]]
        side = 0
        if th > me:
            foe -= th
            side = 1
        pm = me
        i -= 1
    if foe <= 0:
        return 1
    cap = min(coins, foe + 1)
    if left == 1:
        return cap
    mean = (5050 - sum(opened)) / max(1, 100 - len(opened))
    now = foe / left
    cands = []
    for h in hist:
        c = len(h)
        wise = len(cands)
        pts = []
        prior = (0.8, 1.0, 1.04, 1.2, 1.4, 1.7, 2.0)
        w = 1.0106 / 7
        raw = 0.3831
        trust = 1.6377
        if wise:
            prior = (0, 0, 0.4, 0.9, 1.1, 1.5, 2.0, 2.6)
            w = 4.9713 / 8
            raw = 0.705
            trust = 2.4528
        for r in prior:
            pts += [[min(int(r * now), foe), w]]
        j = min(c, 14)
        for t, s, x in h[-14:]:
            j -= 1
            w = 0.8803 ** j
            pts += [[min(t, foe), w * raw], [min(int(t * now / s + 0.5), foe), w * (1 - raw)]]
        if c >= 3:
            er = [0.0] * 6
            res = [[], [], [], [], [], []]
            den = 0.0
            h = h + [[0, now, pm]]
            for j in range(max(1, c - 10), c + 1):
                t, s, x = h[j]
                a, b, y = h[j - 1]
                nr = min(j, 9)
                s1 = sum([r[0] for r in h[j - nr:j]]) / nr
                s2 = sum([r[0] / r[1] for r in h[j - nr:j]]) / nr * s
                pd = [a, a * s / b, s1, s2, x + 1, 0.5 * (s1 + s2)]
                if j < c:
                    w = 0.9008 ** (c - 1 - j)
                    den += w
                    for e in range(6):
                        d = t - pd[e]
                        er[e] += w * abs(d)
                        if j >= c - 6:
                            res[e] += [d]
            if min(er) / den < 0.1652 and not wise:
                for p in pts:
                    p[1] *= 0.15
            er = [(x / den + 0.9028) ** -3.1327 for x in er]
            for e in range(6):
                w = trust * min(c, 14.3083) * er[e] / sum(er) / 6
                j = len(res[e])
                for d in res[e]:
                    j -= 1
                    pts += [[max(0, min(int(pd[e] + d + 0.5), foe)), w * 0.9008 ** j]]
        tot = sum([p[1] for p in pts])
        top = int(max(pts)[0])
        lim = min(top + 4, cap)
        mass = [0.0] * (top + 6)
        pay = 0.0
        for b, w in pts:
            mass[int(b)] += w / tot
            pay += b * w / tot
        acc = 0.0
        ev = 0.0
        m = 1
        out = []
        for b in range(lim + 1):
            pay -= mass[b] * b
            if m > 0 or b == lim:
                out += [[b, acc, ev, pay]]
            m = mass[b]
            ev += m * mean * (1 + wise * 0.6271 * (2 * acc + m - 1))
            acc += m
        cands += [out]
    lo = 0.1
    hi = 8.0
    bonus = 4.0
    for step in range(7):
        lam = (lo * hi) ** 0.5
        mu = 0.0547 * lam
        ua = 0.0
        pa = 0.0
        sa = 0.0
        oa = 0.0
        for g in range(5):
            v = mean * (2 * g + 1) / 5 + bonus
            top = -1e9
            for b, p, e, t in cands[0]:
                u = p * (v - lam * b) + mu * t
                if u > top:
                    top = u
                    r = p
                    s = b
                    d = t
            ua += top / 5
            pa += r / 5
            sa += r * s / 5
            oa += d / 5
        top = -1e9
        for b, p, e, t in cands[1]:
            u = e + p * (bonus - lam * b) + mu * t
            if u > top:
                top = u
                r = p
                s = b
                d = t
        f = min(1.0, r / max(1 - pa + r, 1e-6))
        d = f * oa + (1 - f) * d
        hor = left
        if d * left > foe:
            hor = 0.2826 * left + 0.7174 * foe / d
        if (f * sa + (1 - f) * r * s) * hor > 0.8746 * coins:
            lo = lam
        else:
            hi = lam
        bonus = 0.5 * bonus + 0.5 * max(0.0, min(13.2079, 1.2405 * (ua - top)))
    u = 0.208 * (left - 1) * mean / (coins + foe) ** 2
    mu = (1 - side) * 0.792 * mu + 1.2 * u * coins
    lam = 0.792 * lam + 1.2185 * u * foe
    if peek > 0:
        lam *= 0.79
    top = -1e9
    y = 1
    for b, p, e, t in cands[side]:
        if side == 0:
            e = p * (peek if peek > 0 else mean)
        u = e + p * (bonus - lam * b) + mu * t
        if u > top:
            top = u
            y = b
    return int(max(0, min(y, cap)))
