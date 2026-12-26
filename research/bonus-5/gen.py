import json,sys
# generate restricted pure python from params
T='''def strategy(peek, coins, bids, opened):
    n = len(bids)
    left = 100 - n
    if coins <= 0 or left <= 0:
        return 0
    foe = 2525
    k = 0
    last = 0
    pm = -1
    hist = [[], []]
    for i in range(n):
        me = bids[i][0]
        th = bids[i][1]
        side = 1 if last == 2 else 0
        hist[side] += [[th, max(foe / (100 - i), 0.5), pm]]
        if th > me:
            foe -= th
            last = 2
        elif me > th:
            last = 1
        else:
            last = 0
        pm = me
    if foe <= 0:
        return 1
    cap = min(coins, foe + 1)
    if left == 1:
        return cap
    mean = (5050 - sum(opened)) / max(1, 100 - len(opened))
    now = foe / left
    cands = []
    for side in range(2):
        h = hist[side]
        c = len(h)
        pts = []
        if side == 0:
            for r in (0.8, 1.0, 1.04, 1.2, 1.4, 1.7, 2.0):
                pts += [[min(int(r * now), foe), @pw@ / 7]]
            raw = @rawb@
        else:
            for r in (0, 0, 0.4, 0.9, 1.1, 1.5, 2.0, 2.6):
                pts += [[min(int(r * now), foe), @pwise@ / 8]]
            raw = @rawp@
        for j in range(max(0, c - @hl@), c):
            w = @dec@ ** (c - 1 - j)
            pts += [[min(h[j][0], foe), w * raw]]
            pts += [[min(int(h[j][0] * now / h[j][1] + 0.5), foe), w * (1 - raw)]]
        trust = @ew@ if side == 0 else @side1e@
        if trust > 0 and c >= 3:
            er = [0.0] * 6
            res = [[], [], [], [], [], []]
            den = 0.0
            pd = []
            for j in range(max(1, c - 16), c + 1):
                ms = h[j][1] if j < c else now
                nr = min(j, @rk@)
                s1 = 0.0
                s2 = 0.0
                for r in h[j - nr:j]:
                    s1 += r[0]
                    s2 += r[0] / r[1]
                s1 = s1 / nr
                s2 = s2 / nr * ms
                mine = h[j][2] if j < c else pm
                pd = [h[j - 1][0], h[j - 1][0] * ms / h[j - 1][1], s1, s2, mine + 1, 0.5 * (s1 + s2)]
                if j < c:
                    w = @edec@ ** (c - 1 - j)
                    den += w
                    for e in range(6):
                        d = h[j][0] - pd[e]
                        er[e] += w * abs(d)
                        if j >= c - 8:
                            res[e] += [d]
            if side == 0 and min(er) / den < @tight@:
                for p in pts:
                    p[1] *= 0.15
            ws = 0.0
            for e in range(6):
                er[e] = 1 / (er[e] / den + @epri@) ** @epow@
                ws += er[e]
            for e in range(6):
                nr = len(res[e])
                w = trust * min(c, @ewmax@) * 0.5 * er[e] / ws / 3
                for r in range(nr):
                    x = max(0, min(int(pd[e] + res[e][r] + 0.5), foe))
                    pts += [[x, w * @edec@ ** (nr - 1 - r)]]
        tot = 0.0
        top = 0
        for p in pts:
            tot += p[1]
            top = max(top, p[0])
        lim = min(top + 4, cap)
        mass = [0.0] * (top + 1)
        for p in pts:
            mass[int(p[0])] += p[1] / tot
        hw = [0.0] * (lim + 2)
        hv = [0.0] * (lim + 2)
        pay = 0.0
        acc = 0.0
        for b in range(top + 1):
            m = mass[b]
            if m > 0:
                v = mean
                if side == 1:
                    v = mean + @link@ * mean * (2 * acc + m - 1)
                acc += m
                pay += m * b
                for s in SHIFT:
                    x = max(0, min(b + s[0], lim + 1))
                    hw[x] += m * s[1]
                    hv[x] += m * s[1] * v
        acc = 0.0
        ev = 0.0
        out = []
        for b in range(lim + 1):
            pay -= hw[b] * b
            if b == 0 or hw[b - 1] > 0 or b == lim:
                out += [[b, acc, ev, pay, hw[b]]]
            acc += hw[b]
            ev += hv[b]
        cands += [out]
    lo = 0.1
    hi = 8.0
    lam = 1.0
    bonus = 4.0
    f = 0.5
    for step in range(16):
        lam = (lo * hi) ** 0.5
        mu = @mu@ * lam
        base = [[c[1] * (bonus - lam * c[0]) + mu * c[3], c[1]] for c in cands[0]]
        ua = 0.0
        pa = 0.0
        sa = 0.0
        oa = 0.0
        for g in range(10):
            v = mean * (2 * g + 1) / 10
            sc = [x[0] + v * x[1] for x in base]
            best = max(sc)
            c = cands[0][0]
            for i in range(len(sc)):
                if sc[i] == best:
                    c = cands[0][i]
                    break
            ua += best / 10
            pa += c[1] / 10
            sa += c[1] * c[0] / 10
            oa += c[3] / 10
        ub = -1e9
        y = cands[1][0]
        for c in cands[1]:
            u = c[2] + c[1] * (bonus - lam * c[0]) + mu * c[3]
            if u > ub:
                ub = u
                y = c
        f = min(1.0, y[1] / max(1 - pa + y[1], 1e-6))
        their = f * oa + (1 - f) * y[3]
        hor = left
        if their * left > foe:
            hor = (1 - @hz@) * left + @hz@ * foe / their
        if (f * sa + (1 - f) * y[1] * y[0]) * hor > @lmul@ * coins:
            lo = lam
        else:
            hi = lam
        bonus = 0.5 * bonus + 0.5 * max(0.0, min(@bcap@, @bmul@ * (ua - ub)))
    side = 1 if last == 2 else 0
    mu = (@mu@ if side == 0 else @mup@) * lam
    u = (left - 1) * mean / ((coins + foe) * (coins + foe))
    mu = (1 - @cf@) * mu + @cf@ * @cfm@ * u * coins
    lam = (1 - @cf@) * lam + @cf@ * @cfa@ * u * foe
    bonus = (1 - @bfix@) * bonus + @bfix@ * @bfv@ * mean
    if side == 1:
        lam *= @blam@
    if peek > 0:
        lam *= @plam@
    lam *= 1 + @ghz@ * (left / 100 - 0.5)
    if side == 1:
        bonus *= 1 + @linkfit@
    best = -1e9
    y = 1
    us = []
    for c in cands[side]:
        if side == 1:
            u = c[2]
        elif peek > 0:
            u = c[1] * peek
        else:
            u = c[1] * mean
        u += c[1] * (bonus - lam * c[0]) + mu * c[3] + @tie@ * c[4] * bonus / 2
        us += [u]
        if u > best:
            best = u
            y = c[0]
    tol = @vb@ if peek == 0 else @vp@
    if tol > 0:
        ok = [cands[side][i][0] for i in range(len(us)) if us[i] >= best - tol]
        seed = n * 7919 + coins * 17
        for r in bids:
            seed += r[0] * 31 + r[1] * 13
        y = ok[seed % len(ok)]
    if @wob@ > 0 and n > 0:
        y += (7 * bids[n - 1][0] + 13 * bids[n - 1][1] + 5 * n) % (@wob@ + 1)
    return int(max(@minb@, min(y, cap), 0))
'''
def gen(d,name=None):
    s=T
    for k,v in d.items():
        s=s.replace('@'+k+'@',repr(round(v,4)) )
    q=round(d['sm'],4)
    s=s.replace('SHIFT','((0, %r), (1, %r), (3, %r), (-2, %r))'%(round(1-q,4),round(q*.4,4),round(q*.4,4),round(q*.2,4)))
    assert '@' not in s,s[s.index('@')-30:s.index('@')+20]
    return s
if __name__=='__main__':
    import me
    d=dict(me.defaults,**json.load(open(sys.argv[1])))
    open(sys.argv[2],'w').write(gen(d))
