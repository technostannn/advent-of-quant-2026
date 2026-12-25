def strategy(mine, theirs):
    n = len(mine)
    md = 0
    td = 0
    unp = 0
    lastpun = -5
    hostile = 0
    forg = 0
    retal = 0
    lastthr = -10
    pav = 0
    tftev = 0
    mk = 0
    code = 1
    for i in range(n + 1):
        code = 1
        if i == 0:
            code = 1
        elif i >= 47:
            code = 10
        elif hostile == 1:
            code = 11
        elif unp >= 4 and 5 * unp > i:
            code = 11
        elif pav >= 2 and pav > 2 * tftev:
            if mine[i - 1] == theirs[i - 1]:
                code = 2
            else:
                code = 13
        elif td == 1:
            code = 14
        elif md == 1:
            code = 3
        elif i >= 6 and i <= 44 and retal == 0 and forg >= 1:
            k = 4 - forg
            if k < 2:
                k = 2
            if sum(mine[i - k:i]) == k and sum(theirs[i - k:i]) == k and 4 * mk >= 3 * (i + 1):
                code = 15
        if i < n:
            a = mine[i]
            b = theirs[i]
            if lastthr == i - 1:
                if b == 1:
                    forg = forg + 1
                else:
                    retal = retal + 1
            if a == 0 and td == 0 and md == 0 and (code == 1 or code == 15):
                lastthr = i
            if i >= 1 and mine[i - 1] == 1 and theirs[i - 1] == 0:
                if b == 0:
                    pav = pav + 1
                else:
                    tftev = tftev + 1
            if a == 1 and b == 1:
                md = 0
                td = 0
            elif a == 0 and b == 1:
                if td == 1:
                    td = 0
                    lastpun = i
                else:
                    md = 1
            elif a == 1 and b == 0:
                if md == 1:
                    md = 0
                elif lastpun != i - 1:
                    unp = unp + 1
                    td = 1
            else:
                md = 0
                td = 0
            mk = mk + a
            if i == 1 and theirs[0] == 0 and theirs[1] == 0:
                hostile = 1
    if code < 10:
        return 1
    return 0
