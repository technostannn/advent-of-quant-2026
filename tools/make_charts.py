"""Redraw every chart in charts/ from data/rooms.json. Needs matplotlib."""
import json
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent.parent
DAYS = json.loads((ROOT / "data" / "rooms.json").read_text())["days"]
BLUE, ORANGE, INK, MUTED, GRID = "#257de0", "#f47230", "#191919", "#666666", "#e6e6e6"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11, "text.color": INK, "axes.labelcolor": MUTED, "xtick.color": MUTED, "ytick.color": MUTED, "axes.edgecolor": GRID})


def frame(title, xlabel, ylabel):
    fig, ax = plt.subplots(figsize=(9, 4.4), dpi=150)
    ax.set_title(title, loc="left", fontsize=13, fontweight="bold", color=INK, pad=14)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    ax.grid(axis="y", color=GRID, linewidth=.8)
    ax.set_axisbelow(True)
    ax.tick_params(length=0)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    return fig, ax


def note(ax, x, y, text, dx=0, dy=22, ha="center"):
    ax.annotate(text, (x, y), xytext=(dx, dy), textcoords="offset points", ha=ha, color=INK, fontsize=10.5, arrowprops=dict(arrowstyle="-", color=MUTED, lw=.8))


def save(fig, name):
    fig.tight_layout()
    fig.savefig(ROOT / "charts" / name, facecolor="white")
    plt.close(fig)


def bars(ax, xs, ys, mark=None, width=.8):
    ax.bar(xs, ys, width=width, color=[ORANGE if x == mark else BLUE for x in xs])


def curve(ax, xs, ys, mine, best, mine_text, best_text, mine_off, best_off):
    ax.plot(xs, ys, color=BLUE, lw=2)
    i, j = xs.index(mine), xs.index(best)
    ax.plot([mine], [ys[i]], "o", ms=9, color=ORANGE, mec="white", mew=2)
    ax.plot([best], [ys[j]], "o", ms=9, color=BLUE, mec="white", mew=2)
    note(ax, mine, ys[i], mine_text, *mine_off)
    note(ax, best, ys[j], best_text, *best_off)


fig, ax = frame("Day 1: the average pick was 21.7, so the target was 17.8", "pick (groups of 5)", "players")
b = DAYS["1"]["bins_of_5"]
ax.bar([5 * i + 2.5 for i in range(20)], b, width=4.4, color=BLUE)
ax.axvline(17.77, color=INK, lw=1.2)
ax.text(19, max(b) * 1.04, "target 17.8", color=INK)
ax.set_ylim(0, max(b) * 1.15)
save(fig, "day-01.png")

fig, ax = frame("Day 4: the room piled up at 39 to 49, and 63 beat them", "step you throw at", "total score against the room")
s = DAYS["4"]["score"]
curve(ax, list(range(30, 91)), s[29:90], 59, 63, "mine: 59", "best: 63", (-34, -38), (40, 6))
save(fig, "day-04.png")

fig, ax = frame("Day 11: the room crowded 37 to 39, the best open spot was 25", "guess", "cookies for joining (10,000 jars)")
c = DAYS["11"]["cookies_for_joining"]
bars(ax, list(range(10, 61)), c, 44)
note(ax, 25, c[15], "best, and empty: 25", 96, -4)
note(ax, 44, c[34], "mine: 44", 0, 30)
note(ax, 38, c[28], "most popular: 38", 14, 74)
save(fig, "day-11.png")

fig, ax = frame("Day 15: almost any target from 25 to 62 was fine, mine was not", "target height", "win rate (%)")
w = DAYS["15"]["win_rate_by_target_1_to_100"]
curve(ax, list(range(1, 101)), w, 19, 46, "mine: 19", "best: 46", (-10, 40), (0, -46))
save(fig, "day-15.png")

fig, ax = frame("Day 17: first-flight heights bunched just above 50", "height of the first flight", "players")
h = DAYS["17"]["first_heights_1_to_100"]
bars(ax, list(range(1, 81)), h[:80], 53)
note(ax, 53, h[52], "mine: 53", 48, 14)
note(ax, 56, h[55], "winner: 56", 60, 26)
save(fig, "day-17.png")

fig, ax = frame("Day 19: six arrivals later was worth almost 3 points of win rate", "arrival time", "win rate (%)")
curve(ax, list(range(1, 51)), DAYS["19"]["win_rate_1_to_50"], 13, 19, "mine: 13", "best: 19", (-46, 8), (40, 8))
ax.set_ylim(15, 47)
save(fig, "day-19.png")

fig, ax = frame("Day 22: the profit sat between 16 and 34, where only 1 in 5 people bid", "bid", "net carrots per auction")
v = DAYS["22"]["net_by_bid"]
curve(ax, list(range(101)), v, 26, 24, "mine: 26", "best: 24", (52, 8), (-52, 8))
ax.axhline(0, color=MUTED, lw=.8)
ax.set_ylim(min(v) - 2, 27)
save(fig, "day-22.png")

fig, ax = frame("Day 24: I priced the top two gifts far too high", "gift", "coins needed to win a copy")
real, pred = DAYS["24"]["real_cutoffs"], DAYS["24"]["my_predicted_cutoffs"]
x = list(range(1, 21))
ax.vlines(x, real, pred, color=GRID, lw=3)
ax.plot(x, pred, "o", ms=8, color=ORANGE, mec="white", mew=1.5, label="my prediction")
ax.plot(x, real, "o", ms=8, color=BLUE, mec="white", mew=1.5, label="real cutoff")
ax.set_xticks(x)
ax.legend(frameon=False, loc="upper left")
note(ax, 20, 39, "off by 14", 0, 18)
note(ax, 10, 23, "off by 8", 0, 18)
save(fig, "day-24.png")
