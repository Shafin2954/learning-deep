#!/usr/bin/env python3
"""Draw the explanatory figures of the Python for Data Work course.

    python tools/figures/python_for_data_work.py            # all figures
    python tools/figures/python_for_data_work.py list-and-array # only these

Files go to web/public/figures/python-for-data-work/<name>.png. Names describe the picture, not the
chapter number, so renumbering a course never breaks a link.
"""
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "web/public/figures/python-for-data-work"
BLUE, ORANGE, AQUA, INK, MUTED, GRID = "#257de0", "#f47230", "#00b894", "#191919", "#666666", "#e6e6e6"
plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 11, "text.color": INK, "axes.labelcolor": MUTED,
    "xtick.color": MUTED, "ytick.color": MUTED, "axes.edgecolor": GRID, "axes.titlesize": 12,
    "axes.titlecolor": INK, "axes.spines.top": False, "axes.spines.right": False,
    "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.8, "axes.axisbelow": True,
})


def arrow(ax, tail, tip, color, lw=2.4):
    ax.annotate("", xy=tip, xytext=tail, arrowprops=dict(arrowstyle="-|>", color=color, lw=lw,
                shrinkA=0, shrinkB=0, mutation_scale=16), zorder=4)


def label(ax, xy, text, **kw):
    ax.text(*xy, text, color=kw.pop("color", INK), zorder=6,
            bbox=dict(facecolor="white", edgecolor="none", pad=1.2, alpha=0.9), **kw)


def plane(ax, xlim, ylim):
    ax.set_xlim(*xlim); ax.set_ylim(*ylim); ax.set_aspect("equal")
    ax.axhline(0, color="#bdbdbd", lw=1, zorder=1); ax.axvline(0, color="#bdbdbd", lw=1, zorder=1)
    ax.tick_params(length=0)


def _mini(ax, x, top, rows, W, cols, head=None):
    from matplotlib.patches import Rectangle as R
    if head:
        for j, h in enumerate(head): ax.text(x + sum(W[:j]) + W[j] / 2, top + .2, h, ha="center", color=MUTED, fontsize=10)
    for i, r in enumerate(rows):
        for j, v in enumerate(r): ax.add_patch(R((x + sum(W[:j]), top - .6 * (i + 1)), W[j], .6, fc=cols[r[0]], ec="#9aa7b5", lw=1)); ax.text(x + sum(W[:j]) + W[j] / 2, top - .6 * i - .3, v, ha="center", va="center", fontsize=11)


FIGS = {}


def figure(f):
    FIGS[f.__name__.replace("_", "-")] = f
    return f


@figure
def list_and_array():
    from matplotlib.patches import Rectangle as R
    fig, axes = plt.subplots(1, 2, figsize=(9.2, 3)); v = ["21.5", "23.0", "19.8", "25.1"]; pos = [(0.1, .55), (2.55, 1.05), (1.35, .0), (3.6, .25)]
    for ax, t in zip(axes, ("list", "array")): ax.axis("off"); ax.set_xlim(-.2, 5); ax.set_ylim(-.35, 3.1); ax.set_title(t)
    for k in range(4):
        axes[0].add_patch(R((.4 + k, 2.2), 1, .6, fc="white", ec=BLUE, lw=2)); axes[0].plot(.9 + k, 2.5, "o", color=BLUE, ms=6); x, y = pos[k]
        axes[0].add_patch(R((x, y), 1.05, .5, fc="#fde5d8", ec=ORANGE, lw=1.5)); axes[0].text(x + .52, y + .25, v[k], ha="center", va="center", fontsize=12); axes[0].annotate("", (x + .52, y + .52), (.9 + k, 2.5), arrowprops=dict(arrowstyle="-|>", color=MUTED, lw=1.3))
        axes[1].add_patch(R((.4 + k, 1.3), 1, .6, fc="#dbe9fb", ec=BLUE, lw=2)); axes[1].text(.9 + k, 1.6, v[k], ha="center", va="center", fontsize=12)
    axes[0].text(2.4, 2.93, "references", ha="center", color=MUTED, fontsize=10.5); axes[1].text(2.4, 2.05, "the numbers themselves, 8 bytes each", ha="center", color=MUTED, fontsize=10.5); return fig


@figure
def uint8_circle():
    fig, ax = plt.subplots(figsize=(4.6, 4.3)); ax.axis("off"); ax.set_aspect("equal"); a = lambda v: np.pi / 2 - 2 * np.pi * v / 256; t = np.linspace(0, 2 * np.pi, 300); ax.plot(np.cos(t), np.sin(t), color="#bdbdbd", lw=2)
    for v in (0, 32, 64, 96, 128, 160, 192, 224): ax.plot(np.cos(a(v)), np.sin(a(v)), "o", color=MUTED, ms=5); ax.text(1.17 * np.cos(a(v)), 1.14 * np.sin(a(v)), str(v), ha="center", va="center", color=MUTED)
    s = np.linspace(250, 310, 100); ax.plot(.86 * np.cos(a(s)), .86 * np.sin(a(s)), color=ORANGE, lw=3); arrow(ax, (.86 * np.cos(a(308)), .86 * np.sin(a(308))), (.86 * np.cos(a(311)), .86 * np.sin(a(311))), ORANGE)
    for v, n in ((250, "250"), (54, "54")): ax.plot(np.cos(a(v)), np.sin(a(v)), "o", color=BLUE, ms=11, zorder=5); ax.text(.66 * np.cos(a(v)) - (.06 if v > 99 else .03), .66 * np.sin(a(v)), n, ha="center", va="center", fontsize=13)
    ax.text(.3, .28, "+ 60", fontsize=13, ha="center"); ax.set_xlim(-1.35, 1.35); ax.set_ylim(-1.3, 1.3); return fig


@figure
def cost_per_element():
    import time
    N = np.unique(np.logspace(0, 7.6, 40).astype(int)); T = []
    for n in N:
        a = np.ones(n); r = max(3, int(2e6 / n)); r = min(r, 20000); best = 9
        for _ in range(7):
            s = time.perf_counter()
            for _ in range(r): a + 1
            best = min(best, (time.perf_counter() - s) / r)
        T.append(best / n * 1e9)
    fig, ax = plt.subplots(figsize=(7.4, 3.5)); ax.plot(N, T, "-o", color=BLUE, lw=2, ms=4); ax.set_xscale("log"); ax.set_yscale("log"); ax.set_xlabel("number of elements"); ax.set_ylabel("nanoseconds per element"); ax.axhline(25, color=MUTED, lw=1.5, ls=(0, (4, 3))); ax.text(4e7, 32, "Python loop (about 25 ns)", ha="right", color=INK); return fig


@figure
def sum_along_axes():
    from matplotlib.patches import Rectangle as R
    V = np.array([[120, 80, 150, 210], [40, 60, 50, 90], [300, 280, 310, 420]]); fig, axes = plt.subplots(1, 2, figsize=(9.6, 3.3))
    for ax, t in zip(axes, ("sum(axis=0): one number per column", "sum(axis=1): one number per row")):
        ax.axis("off"); ax.set_title(t); ax.set_xlim(-.3, 6.3); ax.set_ylim(-1.75, 3.15)
        for i in range(3):
            for j in range(4): ax.add_patch(R((j, 2 - i), 1, 1, fc="white", ec="#bdbdbd", lw=1.2)); ax.text(j + .5, 2.5 - i, V[i, j], ha="center", va="center", fontsize=12)
    for j in range(4): axes[0].add_patch(R((j, -1.6), 1, .8, fc="#dbe9fb", ec=BLUE, lw=1.6)); axes[0].text(j + .5, -1.2, V[:, j].sum(), ha="center", va="center", fontsize=12); axes[0].annotate("", (j + .5, -.75), (j + .5, -.05), arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=2))
    for i in range(3): axes[1].add_patch(R((4.9, 2.1 - i), 1.1, .8, fc="#fde5d8", ec=ORANGE, lw=1.6)); axes[1].text(5.45, 2.5 - i, V[i].sum(), ha="center", va="center", fontsize=12); axes[1].annotate("", (4.85, 2.5 - i), (4.05, 2.5 - i), arrowprops=dict(arrowstyle="-|>", color=ORANGE, lw=2))
    return fig


@figure
def view_of_array():
    from matplotlib.patches import Rectangle as R
    fig, ax = plt.subplots(figsize=(7.6, 2.5)); ax.axis("off"); ax.set_xlim(-1.7, 8.1); ax.set_ylim(-1.75, 1.3)
    for k in range(8): h = k in (1, 3, 5, 7); ax.add_patch(R((k, 0), 1, .8, fc="#dbe9fb" if h else "white", ec=BLUE, lw=1.8)); ax.text(k + .5, .4, 10 + k, ha="center", va="center", fontsize=12.5); ax.text(k + .5, 1.0, k, ha="center", color=MUTED, fontsize=10)
    for j, k in enumerate((1, 3, 5, 7)): ax.add_patch(R((1 + j * 1.5, -1.65), 1, .6, fc="white", ec=ORANGE, lw=1.6, ls="--")); ax.text(1.5 + j * 1.5, -1.35, f"v[{j}]", ha="center", va="center", fontsize=11.5); ax.annotate("", (k + .5, -.05), (1.5 + j * 1.5, -1.02), arrowprops=dict(arrowstyle="-|>", color=ORANGE, lw=1.6))
    ax.text(-.2, .4, "array a", ha="right", va="center", fontsize=12); ax.text(-.2, -1.35, "v = a[1::2]", ha="right", va="center", fontsize=12); return fig


@figure
def pairs_and_blocks():
    from matplotlib.patches import Rectangle as R
    fig, axes = plt.subplots(1, 2, figsize=(8.8, 3.2)); r, c = [0, 2, 3], [1, 4, 2]
    for ax, S, t, col in ((axes[0], set(zip(r, c)), "M[[0, 2, 3], [1, 4, 2]]", "#dbe9fb"), (axes[1], {(i, j) for i in r for j in c}, "M[np.ix_([0, 2, 3], [1, 4, 2])]", "#fde5d8")):
        ax.axis("off"); ax.set_title(t, family="DejaVu Sans Mono", fontsize=11); ax.set_xlim(-.6, 5.1); ax.set_ylim(-.1, 4.6)
        for i in range(4):
            ax.text(-.3, 3.5 - i, i, ha="center", va="center", color=MUTED)
            for j in range(5): ax.add_patch(R((j, 3 - i), 1, 1, fc=col if (i, j) in S else "white", ec="#bdbdbd", lw=1.2)); ax.text(j + .5, 3.5 - i, 5 * i + j, ha="center", va="center", fontsize=12)
        for j in range(5): ax.text(j + .5, 4.25, j, ha="center", va="center", color=MUTED)
    return fig


@figure
def broadcast_column_row():
    from matplotlib.patches import Rectangle as R
    p, r = [10, 25, 40, 5], ["1", "1.1", "120"]; fig, ax = plt.subplots(figsize=(9.6, 3.1)); ax.axis("off"); ax.set_xlim(-.2, 13.4); ax.set_ylim(-.9, 4.5)
    def grid(x, f, col, solid):
        for i in range(4):
            for j in range(3): s = solid(i, j); ax.add_patch(R((x + j, 3 - i), 1, 1, fc=col if s else "white", ec="#9aa7b5" if s else "#d0d0d0", lw=1.3, ls="-" if s else "--")); ax.text(x + j + .5, 3.5 - i, f(i, j), ha="center", va="center", fontsize=12, color=INK if s else "#8a8a8a")
    grid(0, lambda i, j: p[i], "#dbe9fb", lambda i, j: j == 0); grid(4.6, lambda i, j: r[j], "#fde5d8", lambda i, j: i == 0); grid(9.9, lambda i, j: f"{p[i] * float(r[j]):g}", "#eef7f4", lambda i, j: True)
    for x, t in ((3.8, "×"), (8.75, "=")): ax.text(x, 2, t, fontsize=20, ha="center", va="center")
    for x, t in ((1.5, "shape (4, 1)"), (6.1, "shape (3,)"), (11.4, "shape (4, 3)")): ax.text(x, -.55, t, ha="center", color=MUTED, fontsize=12)
    return fig


@figure
def strides_transpose():
    from matplotlib.patches import Rectangle as R
    fig, ax = plt.subplots(figsize=(9.2, 4)); ax.axis("off"); ax.set_xlim(-.3, 12.3); ax.set_ylim(-1.2, 5.6); S = ["#dbe9fb", "#fde5d8", "#d9f3ec"]
    for i in range(3):
        for j in range(4): k = 4 * i + j; ax.add_patch(R((.3 + j * .9, 4.2 - i * .9), .9, .9, fc=S[i], ec="#9aa7b5", lw=1.1)); ax.text(.75 + j * .9, 4.65 - i * .9, k, ha="center", va="center", fontsize=12); ax.add_patch(R((7.9 + i * .9, 4.2 - j * .9 + .3), .9, .9, fc=S[i], ec="#9aa7b5", lw=1.1)); ax.text(8.35 + i * .9, 4.65 - j * .9 + .3, k, ha="center", va="center", fontsize=12); ax.add_patch(R((k, -.2), 1, .8, fc=S[i], ec="#9aa7b5", lw=1.1)); ax.text(k + .5, .2, k, ha="center", va="center", fontsize=12)
    ax.text(4.1, 4.3, "M\nstrides (32, 8)", va="center", fontsize=12); ax.text(10.8, 4.3, "M.T\nstrides\n(8, 32)", va="center", fontsize=12); ax.text(6, -.75, "the same twelve places in memory", ha="center", color=MUTED, fontsize=11.5)
    for x, y in ((2.1, 2.3), (9.25, 1.7)): ax.annotate("", (x + (1.2 if x < 5 else -.9), .75), (x, y), arrowprops=dict(arrowstyle="-|>", color=MUTED, lw=1.6))
    return fig


@figure
def einsum_letters():
    from matplotlib.patches import Rectangle as R
    fig, ax = plt.subplots(figsize=(8.6, 2.9)); ax.axis("off"); ax.set_xlim(-.9, 13.2); ax.set_ylim(-.7, 4.6)
    def box(x, h, w, c, hl, t):
        ax.add_patch(R((x, 3.3 - h), w, h, fc="white", ec=c, lw=2))
        if hl == "row": ax.add_patch(R((x, 3.3 - .9), w, .5, fc=ORANGE, alpha=.35, lw=0))
        elif hl == "col": ax.add_patch(R((x + .6, 3.3 - h), .5, h, fc=ORANGE, alpha=.35, lw=0))
        else: ax.add_patch(R((x + .6, 3.3 - .9), .5, .5, fc=AQUA, alpha=.45, lw=0))
        ax.text(x + w / 2, 3.3 - h / 2 - (.25 if hl == "row" else 0), t, ha="center", va="center", fontsize=14)
    box(0, 2.1, 3, BLUE, "row", "A"); box(5, 3, 1.5, BLUE, "col", ""); ax.text(5.3, 1.7, "B", fontsize=14, ha="center"); box(9.4, 2.1, 1.5, INK, "one", ""); ax.text(10.5, 1.55, "C", fontsize=14, ha="center")
    for x, y, t in ((-.45, 2.25, "i"), (1.5, 3.65, "l"), (4.55, 1.8, "l"), (5.75, 3.65, "j"), (8.95, 2.25, "i"), (10.15, 3.65, "j")): ax.text(x, y, t, ha="center", va="center", fontsize=16, family="DejaVu Sans Mono", color=ORANGE if t == "l" else INK, fontweight="bold" if t == "l" else None)
    ax.text(3.9, 2.25, "·", fontsize=24, ha="center", va="center"); ax.text(7.8, 2.25, "=", fontsize=20, ha="center", va="center"); ax.text(5.6, -.45, "l: shared by both inputs, missing in the result, summed over", ha="center", color=MUTED, fontsize=11.5); return fig


@figure
def lift_simulation():
    t = np.random.default_rng(1).normal(75, 15, (200_000, 12)).sum(1); e = np.arange(660, 1141, 10); h = np.histogram(t, e)[0]; fig, ax = plt.subplots(figsize=(7.6, 3.1)); ax.bar(e[:-1] + 5, h / 1000, 9.2, color=["#a9c9f3" if x < 1000 else ORANGE for x in e[:-1]]); ax.axvline(1000, color=INK, lw=1.5, ls=(0, (4, 3))); ax.text(1006, 13, f"limit 1,000 kg\n{(t > 1000).mean():.1%} above", color=INK, va="center"); ax.set_xlabel("total weight in kg"); ax.set_ylabel("groups in thousands"); ax.grid(axis="x", visible=False); return fig


@figure
def series_alignment():
    from matplotlib.patches import Rectangle as R
    fig, ax = plt.subplots(figsize=(8.6, 3.3)); ax.axis("off"); ax.set_xlim(-.1, 12.6); ax.set_ylim(-.15, 4.7)
    A = [("apples", 10), ("pears", 4), ("plums", 7)]; B = [("plums", 1), ("apples", 12), ("cherries", 5)]; C = [("apples", "22"), ("cherries", "NaN"), ("pears", "NaN"), ("plums", "8")]
    def t(x, rows, title, c, top=4):
        for i, (k, v) in enumerate(rows): ax.add_patch(R((x, top - .8 - i * .8), 1.7, .7, fc="white", ec="#c8c8c8")); ax.add_patch(R((x + 1.7, top - .8 - i * .8), .95, .7, fc=c, ec="#9aa7b5")); ax.text(x + .12, top - .45 - i * .8, k, va="center", fontsize=11.5); ax.text(x + 2.17, top - .45 - i * .8, v, ha="center", va="center", fontsize=11.5)
        ax.text(x + 1.3, top + .25, title, ha="center", color=MUTED)
    t(0, A, "january", "#dbe9fb"); t(5, B, "february", "#fde5d8"); t(9.9, C, "sum", "#eef7f4")
    for i, j in ((0, 1), (2, 0)): ax.plot([2.7, 4.95], [3.55 - i * .8, 3.55 - j * .8], color=MUTED, lw=1.8)
    ax.text(3.8, .9, "equal labels\nare joined", ha="center", va="center", color=MUTED, fontsize=10.5); ax.annotate("", (9.75, 2.6), (7.85, 2.6), arrowprops=dict(arrowstyle="-|>", color=MUTED, lw=1.8)); return fig


@figure
def dataframe_anatomy():
    from matplotlib.patches import Rectangle as R
    H = ["title", "year", "pages", "price"]; D = [["Gitanjali", 1910, 104, 8.5], ["Emma", 1815, 474, 11.0], ["Dune", 1965, 612, 14.9], ["Ulysses", 1922, 730, 16.0]]; T = ["str", "int64", "int64", "float64"]; W = [1.9, 1.3, 1.3, 1.3]; X = [1] + list(1 + np.cumsum(W))
    fig, ax = plt.subplots(figsize=(8, 3.5)); ax.axis("off"); ax.set_xlim(-1.5, 9.6); ax.set_ylim(-1.15, 4.75)
    for j in range(4):
        ax.add_patch(R((X[j], 3.2), W[j], .7, fc="#fde5d8", ec="#9aa7b5")); ax.text(X[j] + W[j] / 2, 3.55, H[j], ha="center", va="center", fontsize=12); ax.text(X[j] + W[j] / 2, -.35, T[j], ha="center", color=MUTED, fontsize=10.5)
        for i in range(4): ax.add_patch(R((X[j], 2.5 - .7 * i), W[j], .7, fc="#dbe9fb" if j == 3 else "white", ec="#9aa7b5")); ax.text(X[j] + W[j] / 2, 2.85 - .7 * i, D[i][j], ha="center", va="center", fontsize=12)
    for i in range(4): ax.add_patch(R((.3, 2.5 - .7 * i), .6, .7, fc="#d9f3ec", ec="#9aa7b5")); ax.text(.6, 2.85 - .7 * i, i, ha="center", va="center", fontsize=12)
    ax.text(.1, 1.8, "index", ha="right", va="center", fontsize=12); ax.text(3.9, 4.25, "columns", ha="center", fontsize=12); ax.text(7.1, 1.8, 'books["price"]:\na Series', va="center", fontsize=12); ax.text(.1, -.25, "types", ha="right", va="center", color=MUTED, fontsize=10.5); return fig


@figure
def regex_match():
    from matplotlib.patches import Rectangle as R
    fig, ax = plt.subplots(figsize=(7.6, 2.7)); ax.axis("off"); ax.set_xlim(-.2, 9.6); ax.set_ylim(-.2, 3.6); C = {5: "#dbe9fb", 6: "#dbe9fb", 7: "#dbe9fb", 8: "#fde5d8"}
    for k, c in enumerate("Salt 500g"): ax.add_patch(R((k + .2, .2), .95, .9, fc=C.get(k, "white"), ec="#9aa7b5")); ax.text(k + .67, .65, c, ha="center", va="center", fontsize=15, family="DejaVu Sans Mono")
    for x, t, n, tx, col in ((3.0, r"([\d.]+)", "digits and points", 6.67, BLUE), (5.3, r"\s*", "spaces", 8.17, MUTED), (7.5, "(kg|g|ml|l)", "one of the units", 8.75, ORANGE)):
        ax.text(x, 3.15, t, ha="center", fontsize=14, family="DejaVu Sans Mono"); ax.text(x, 2.7, n, ha="center", color=MUTED, fontsize=10); ax.annotate("", (tx, 1.15), (x, 2.55), arrowprops=dict(arrowstyle="-|>", color=col, lw=1.8))
    return fig


@figure
def split_apply_combine():
    O = [("Dhaka", 250), ("Khulna", 80), ("Dhaka", 50), ("Sylhet", 100), ("Khulna", 120), ("Dhaka", 300)]; C = {"Dhaka": "#dbe9fb", "Khulna": "#fde5d8", "Sylhet": "#d9f3ec"}; fig, ax = plt.subplots(figsize=(9.6, 3.7)); ax.axis("off"); ax.set_xlim(-.1, 13.4); ax.set_ylim(-.6, 4.9); _mini(ax, 0, 4, O, [1.4, .9], C, ["city", "amount"]); tops = [4.3, 2.3, .7]
    for c, t in zip(C, tops): rows = [o for o in O if o[0] == c]; _mini(ax, 4.2, t, rows, [1.4, .9], C); s = sum(r[1] for r in rows); m = t - .3 * len(rows); _mini(ax, 8, m + .3, [("", s)], [0, .9], {"": C[c]}); ax.annotate("", (7.9, m), (6.6, m), arrowprops=dict(arrowstyle="-|>", color=MUTED, lw=1.6)); ax.annotate("", (4.1, m), (2.4, 2.2), arrowprops=dict(arrowstyle="-|>", color=MUTED, lw=1.3)); ax.annotate("", (10.6, 2.2), (9, m), arrowprops=dict(arrowstyle="-|>", color=MUTED, lw=1.3))
    _mini(ax, 10.8, 3.1, [("Dhaka", 600), ("Khulna", 200), ("Sylhet", 100)], [1.4, .9], C, ["city", "sum"])
    for x, t in ((3.3, "split"), (7.25, "apply"), (9.8, "combine")): ax.text(x, -.45, t, ha="center", fontsize=13)
    return fig


@figure
def aggregate_transform():
    O = [("Dhaka", 250), ("Khulna", 80), ("Dhaka", 50), ("Sylhet", 100), ("Khulna", 120), ("Dhaka", 300)]; M = {"Dhaka": 200, "Khulna": 100, "Sylhet": 100}; C = {"Dhaka": "#dbe9fb", "Khulna": "#fde5d8", "Sylhet": "#d9f3ec"}; fig, ax = plt.subplots(figsize=(9.4, 3.1)); ax.axis("off"); ax.set_xlim(-.1, 12.6); ax.set_ylim(-.1, 4.5)
    _mini(ax, 4.9, 3.8, O, [1.4, .9], C, ["city", "amount"]); _mini(ax, 0, 2.9, list(M.items()), [1.4, .9], C, ["city", "mean"]); _mini(ax, 9.7, 3.8, [(c, v, M[c]) for c, v in O], [1.1, .8, .8], C, ["city", "amount", "mean"])
    for a, b, t in ((4.8, 2.4, 'agg("mean")'), (7.3, 9.6, 'transform("mean")')): ax.annotate("", (b, 2), (a, 2), arrowprops=dict(arrowstyle="-|>", color=MUTED, lw=1.8)); ax.text((a + b) / 2, 2.15, t, ha="center", fontsize=9.5, family="DejaVu Sans Mono")
    return fig


@figure
def join_kinds():
    O = [(1, 11, 50), (2, 12, 20), (3, 11, 70), (4, 99, 10)]; N = {11: "Ana", 12: "Bo", 13: "Cleo"}; fig, axes = plt.subplots(1, 3, figsize=(9.6, 3.2)); C = {1: "#dbe9fb", 2: "#dbe9fb", 3: "#dbe9fb", 4: "#dbe9fb", "": "#dbe9fb"}
    from matplotlib.patches import Rectangle as R
    for ax, k in zip(axes, ("inner", "left", "outer")):
        rows = [(a, b, c, N.get(b, "")) for a, b, c in O if k != "inner" or b in N]; rows += [("", 13, "", "Cleo")] if k == "outer" else []; ax.axis("off"); ax.set_xlim(0, 4.4); ax.set_ylim(-.1, 5.3); ax.text(2.15, 4.75, f'how="{k}"', ha="center", fontsize=12.5)
        for j, h in enumerate(("order", "customer", "amount", "name")): ax.text([.45, 1.45, 2.55, 3.55][j], 4.2, h, ha="center", color=MUTED, fontsize=9.5)
        for i, r in enumerate(rows):
            for j, v in enumerate(r): x, w = [0, .9, 2, 3.1][j], [.9, 1.1, 1.1, .95][j]; ax.add_patch(R((x, 3.3 - .75 * i), w, .7, fc="#efefef" if v == "" else ("#fde5d8" if j == 3 else "#dbe9fb"), ec="#9aa7b5")); ax.text(x + w / 2, 3.65 - .75 * i, v, ha="center", va="center", fontsize=11)
    return fig


@figure
def wide_long():
    from matplotlib.patches import Rectangle as R
    W = [("Oslo", -4, 18), ("Rome", 8, 27), ("Dhaka", 19, 29)]; fig, ax = plt.subplots(figsize=(8.4, 3.4)); ax.axis("off"); ax.set_xlim(-.1, 11); ax.set_ylim(-.1, 5); J, L = "#dbe9fb", "#fde5d8"
    for i, (c, a, b) in enumerate(W):
        for j, v in enumerate((c, a, b)): ax.add_patch(R((j * 1.15, 2.9 - .65 * i), 1.15, .65, fc=["white", J, L][j], ec="#9aa7b5")); ax.text(j * 1.15 + .57, 3.22 - .65 * i, v, ha="center", va="center", fontsize=11.5)
    for j, h in enumerate(("city", "jan", "jul")): ax.text(j * 1.15 + .57, 3.7, h, ha="center", color=MUTED, fontsize=11)
    rows = [(c, "jan", a) for c, a, _ in W] + [(c, "jul", b) for c, _, b in W]
    for i, r in enumerate(rows):
        for j, v in enumerate(r): ax.add_patch(R((7 + j * 1.25, 3.75 - .65 * i), 1.25, .65, fc="white" if j == 0 else (J if r[1] == "jan" else L), ec="#9aa7b5")); ax.text(7.62 + j * 1.25, 4.07 - .65 * i, v, ha="center", va="center", fontsize=11.5)
    for j, h in enumerate(("city", "month", "temperature")): ax.text(7.62 + j * 1.25, 4.55, h, ha="center", color=MUTED, fontsize=10)
    for y, a, b, t in ((2.9, 3.9, 6.6, "melt"), (1.9, 6.6, 3.9, "pivot")): ax.annotate("", (b, y), (a, y), arrowprops=dict(arrowstyle="-|>", color=MUTED, lw=2)); ax.text(5.25, y + .15, t, ha="center", fontsize=12.5)
    return fig


@figure
def unstack_level():
    from matplotlib.patches import Rectangle as R
    V = {"Dhaka": (10, 12, 15), "Khulna": (4, 5, 5)}; Y = (2022, 2023, 2024); F = ["#dbe9fb", "#fde5d8", "#d9f3ec"]; fig, ax = plt.subplots(figsize=(8.6, 3.2)); ax.axis("off"); ax.set_xlim(-.1, 11.6); ax.set_ylim(-.1, 4.9)
    for a, (c, v) in enumerate(V.items()):
        ax.add_patch(R((0, 3.55 - 1.95 * a - 1.3), 1.5, 1.95, fc="white", ec="#9aa7b5")); ax.text(.75, 3.22 - 1.95 * a, c, ha="center", va="center", fontsize=12)
        for b in range(3): y = 3.55 - .65 * (3 * a + b); ax.add_patch(R((1.5, y), 1.1, .65, fc=F[b], ec="#9aa7b5")); ax.text(2.05, y + .32, Y[b], ha="center", va="center", fontsize=11.5); ax.add_patch(R((2.6, y), .9, .65, fc=F[b], ec="#9aa7b5")); ax.text(3.05, y + .32, v[b], ha="center", va="center", fontsize=11.5); ax.add_patch(R((8.2 + b * 1.1, 2.3 - .65 * a), 1.1, .65, fc=F[b], ec="#9aa7b5")); ax.text(8.75 + b * 1.1, 2.62 - .65 * a, v[b], ha="center", va="center", fontsize=11.5); ax.add_patch(R((8.2 + b * 1.1, 2.95), 1.1, .65, fc=F[b], ec="#9aa7b5")); ax.text(8.75 + b * 1.1, 3.27, Y[b], ha="center", va="center", fontsize=11.5)
        ax.add_patch(R((6.7, 2.3 - .65 * a), 1.5, .65, fc="white", ec="#9aa7b5")); ax.text(7.45, 2.62 - .65 * a, c, ha="center", va="center", fontsize=12)
    for x, t in ((.75, "city"), (2.05, "year"), (3.05, "tea")): ax.text(x, 4.4, t, ha="center", color=MUTED, fontsize=11)
    ax.annotate("", (6.5, 2.3), (3.7, 2.3), arrowprops=dict(arrowstyle="-|>", color=MUTED, lw=2)); ax.text(5.1, 2.5, 'unstack("year")', ha="center", fontsize=10.5, family="DejaVu Sans Mono"); return fig


@figure
def time_zones():
    fig, ax = plt.subplots(figsize=(8.6, 2.7)); ax.set_ylim(-.6, 2.7); ax.set_xlim(-16, 16)
    for s in ax.spines.values(): s.set_visible(False)
    ax.set_xticks([]); ax.set_yticks([]); ax.grid(False)
    for y, (z, o) in zip((2, 1, 0), (("Dhaka", 6), ("UTC", 0), ("New York", -5))):
        loc = 2.5 - 6 + o; mid = -(loc % 24); mids = [m for m in (mid - 24, mid, mid + 24) if -12 < m < 14]; ax.plot([-12, 14], [y, y], color="#9aa7b5", lw=2)
        for m in mids: ax.plot([m, m], [y - .14, y + .14], color=INK, lw=2); ax.text(m + .3, y + .22, "10 January", fontsize=9.5, color=MUTED, bbox=dict(fc="white", ec="none", pad=1)); ax.text(m - .3, y + .22, "9 January", fontsize=9.5, color=MUTED, ha="right")
        ax.plot(0, y, "o", color=BLUE, ms=9, zorder=5); ax.text(.35, y - .34, f"{int(loc % 24):02d}:30", fontsize=12); ax.text(-12.6, y, z, ha="right", va="center", fontsize=12)
    ax.axvline(0, color=BLUE, lw=1.3, ls=(0, (4, 3)), zorder=0); return fig


@figure
def rolling_co2():
    import statsmodels.api as sm
    m = sm.datasets.co2.load_pandas().data["co2"].resample("MS").mean().interpolate(); t, c = m.rolling(12).mean(), m.rolling(12, center=True).mean(); s = slice("1990", "1996"); fig, ax = plt.subplots(figsize=(8.2, 3.5)); ax.plot(m[s].index, m[s], color="#b5b5b5", lw=1.6); ax.plot(t[s].index, t[s], color=BLUE, lw=2.2); ax.plot(c[s].index, c[s], color=ORANGE, lw=2.2); ax.set_ylabel("CO$_2$ in ppm"); e = m[s].index[-1]; ax.set_xlim(m[s].index[0], e + (e - m[s].index[0]) * .17); ax.text(e, c[s].iloc[-1] + .5, "  centred", va="center"); ax.text(e, t[s].iloc[-1] - .6, "  trailing", va="center"); ax.annotate("monthly", (m.loc["1991-05"].index[0], m.loc["1991-05"].iloc[0]), xytext=(-8, 12), textcoords="offset points", color=MUTED, ha="center"); return fig


@figure
def row_loops():
    import pandas as pd, time
    rng = np.random.default_rng(0); d = pd.DataFrame({"city": rng.choice(["Dhaka", "Khulna", "Sylhet"], 20000), "amount": rng.gamma(2, 50, 20000)})
    F = {"iterrows": lambda: [r["amount"] * 1.15 if r["city"] == "Dhaka" else r["amount"] for _, r in d.iterrows()], "apply(axis=1)": lambda: d.apply(lambda r: r["amount"] * 1.15 if r["city"] == "Dhaka" else r["amount"], axis=1), "zip over columns": lambda: [a * 1.15 if c == "Dhaka" else a for c, a in zip(d["city"], d["amount"])], "whole columns": lambda: d["amount"].where(d["city"] != "Dhaka", d["amount"] * 1.15)}; T = []
    for f in F.values():
        b = 9e9
        for _ in range(3): s = time.perf_counter(); f(); b = min(b, time.perf_counter() - s)
        T.append(b * 1000)
    fig, ax = plt.subplots(figsize=(7.8, 2.7)); y = np.arange(4)[::-1]; ax.plot(T, y, "o", color=BLUE, ms=10); ax.hlines(y, .1, T, color="#a9c9f3", lw=2); ax.set_xscale("log"); ax.set_xlim(.1, 3000); ax.set_yticks(y, F); ax.set_ylim(-.6, 3.6); ax.set_xlabel("milliseconds"); ax.grid(axis="y", visible=False)
    for a, b in zip(T, y): ax.text(a * 1.25, b, f"{a:.1f}" if a < 10 else f"{a:.0f}", va="center")
    return fig


@figure
def category_codes():
    from matplotlib.patches import Rectangle as R
    V = ["Dhaka", "Khulna", "Dhaka", "Sylhet", "Khulna", "Dhaka"]; K = ["Dhaka", "Khulna", "Sylhet"]; C = ["#dbe9fb", "#fde5d8", "#d9f3ec"]; fig, ax = plt.subplots(figsize=(8, 3)); ax.axis("off"); ax.set_xlim(-.1, 10.8); ax.set_ylim(-.1, 4.6)
    for i, v in enumerate(V): k = K.index(v); y = 3.1 - .6 * i; ax.add_patch(R((0, y), 2, .6, fc=C[k], ec="#9aa7b5")); ax.text(1, y + .3, v, ha="center", va="center", fontsize=12); ax.add_patch(R((5, y), .8, .6, fc=C[k], ec="#9aa7b5")); ax.text(5.4, y + .3, k, ha="center", va="center", fontsize=12)
    for k, v in enumerate(K): y = 2.3 - .6 * k; ax.add_patch(R((7.5, y), .7, .6, fc=C[k], ec="#9aa7b5")); ax.add_patch(R((8.2, y), 2, .6, fc=C[k], ec="#9aa7b5")); ax.text(7.85, y + .3, k, ha="center", va="center", fontsize=12); ax.text(9.2, y + .3, v, ha="center", va="center", fontsize=12)
    for x, y, t in ((1, 4, "text"), (5.4, 4, "codes"), (8.85, 3.2, "categories")): ax.text(x, y, t, ha="center", color=MUTED, fontsize=11.5)
    ax.annotate("", (4.7, 1.9), (2.3, 1.9), arrowprops=dict(arrowstyle="-|>", color=MUTED, lw=1.8)); return fig


@figure
def lazy_plan():
    from matplotlib.patches import FancyBboxPatch as B
    fig, ax = plt.subplots(figsize=(9, 2.9)); ax.axis("off"); ax.set_xlim(-.1, 15); ax.set_ylim(-.2, 4.5)
    for y, lab, S in ((2.6, "step by step", [("read all\n4 columns", 3.2, 1), ("group all\ncities", 3.2, 1), ("keep\nDhaka", 3.2, 0)]), (.3, "optimized", [("read 3 columns,\nonly Dhaka", 3.2, 2), ("group\nDhaka", 3.2, 2)])):
        ax.text(0, y + .65, lab, va="center", fontsize=12); x = 3.2
        for k, (t, w, c) in enumerate(S):
            ax.add_patch(B((x, y), w, 1.3, boxstyle="round,pad=0,rounding_size=.15", fc=["#eef1f4", "#fde5d8", "#d9f3ec"][c], ec="#9aa7b5")); ax.text(x + w / 2, y + .65, t, ha="center", va="center", fontsize=11.5)
            if k: ax.annotate("", (x - .1, y + .65), (x - .8, y + .65), arrowprops=dict(arrowstyle="-|>", color=MUTED, lw=1.8))
            x += w + .9
    return fig


@figure
def figure_anatomy():
    fig = plt.figure(figsize=(8.6, 4.4)); ax = fig.add_axes([.24, .2, .5, .56]); x = np.linspace(0, 10, 11); y = np.array([1, 2, 2.4, 3.5, 3.3, 4.6, 5.2, 5, 6.3, 6.9, 7.4]); ax.plot(x, y, color=BLUE, lw=2.2, label="measured"); ax.scatter(x[::2], y[::2] - 1, color=ORANGE, zorder=4, label="expected"); ax.legend(frameon=False, loc="upper left"); ax.set_xlabel("time in s"); ax.set_ylabel("distance in m"); ax.set_title("A title", color=INK); ax.set_xlim(0, 10); ax.set_ylim(0, 9)
    fig.patches.append(plt.Rectangle((.012, .02), .976, .955, transform=fig.transFigure, fill=False, ec="#9aa7b5", lw=1.5)); fig.text(.03, .915, "Figure:  plt.subplots(), fig.savefig()", fontsize=10.5)
    def n(t, xy, xt, c="axes fraction"): ax.annotate(t, xy, xytext=xt, xycoords=c, textcoords="figure fraction", va="center", fontsize=10.5, arrowprops=dict(arrowstyle="-", color=MUTED, lw=1.1))
    n("ax.set_title()", (.6, 1.06), (.77, .8)); n("ax.plot()", (9.5, 7.15), (.79, .62), "data"); n("ax.scatter()", (8.05, 5.3), (.79, .5), "data"); n("ax.set_xlim()", (1, 0), (.79, .3)); n("ax.set_xlabel()", (.6, -.18), (.77, .1)); n("ax.legend()", (.0, .9), (.03, .74)); n("ax.set_ylabel()", (-.09, .32), (.03, .33)); return fig


# Figures that are the output of a program in the text. The program itself is taken from the chapter, so that the image and the
# code always agree. Every image link belongs to the last python block before it.
PROGRAMS = {"26-figures-axes": ["first-figure", "three-kinds", "small-multiples", "linear-log", "heat-map"],
            "27-statistical-interactive-plots": ["seaborn-scatter", "box-and-points", "regression-plot", "panels", "one-message"]}


def draw_programs(chapter, wanted):
    import re
    text = (ROOT / "courses" / "python-for-data-work" / f"{chapter}.mdx").read_text()
    links = {n: text.index(f"/{n}.png)") for n in PROGRAMS[chapter]}
    ns, show, done = {"__name__": "__main__"}, plt.show, set(); plt.show = lambda *a, **k: None
    with matplotlib.rc_context(matplotlib.rcParamsDefault), __import__("contextlib").redirect_stdout(__import__("io").StringIO()):
        matplotlib.use("Agg")
        for m in re.finditer(r"^```python\n(.*?)^```$", text, re.S | re.M):
            if m.start() > max(links.values()): break
            exec(compile(m.group(1), chapter, "exec"), ns)
            for n in [n for n, p in links.items() if p > m.end() and n not in done and "```python" not in text[m.end():p]]:
                done.add(n); f = plt.gcf()
                if n in wanted: f.savefig(OUT / f"{n}.png", dpi=160, facecolor="white", bbox_inches="tight", pad_inches=.1)
            plt.close("all")
    plt.show = show; print(*[n for n in PROGRAMS[chapter] if n in wanted], sep="\n")


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    names = sys.argv[1:] or [*FIGS, *sum(PROGRAMS.values(), [])]
    for name in [n for n in names if n in FIGS]:
        fig = FIGS[name](); name == "figure-anatomy" or fig.tight_layout(); fig.savefig(OUT / f"{name}.png", dpi=160, facecolor="white"); plt.close(fig); print(name)
    for chapter, its in PROGRAMS.items():
        if set(its) & set(names): draw_programs(chapter, names)
