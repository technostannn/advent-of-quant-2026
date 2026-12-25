def strategy(x, bids):
    bid = bids[-1] if bids else 0
    if bid >= 99:
        return 0
    if x <= 19:
        t = 47
    elif x <= 22:
        t = 49
    elif x <= 31:
        t = 50
    elif x <= 33:
        t = 51
    elif x <= 42:
        t = 69
    elif x <= 72:
        t = 89
    elif x <= 85:
        t = 94
    elif x <= 88:
        t = 95
    elif x <= 93:
        t = 96
    elif x <= 95:
        t = 97
    elif x <= 100:
        t = 99
    if bid < t:
        return bid + 1
    return 0
