#!/usr/bin/env python3
"""Draw the explanatory figures of the Applied / Competition ML course.

    python tools/figures/competition_ml.py            # all figures
    python tools/figures/competition_ml.py leaderboard-noise  # only these

Files go to web/public/figures/competition-ml/<name>.png. Names describe the picture, not the
chapter number, so renumbering a course never breaks a link.
"""
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "web/public/figures/competition-ml"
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


FIGS = {}


def figure(f):
    FIGS[f.__name__.replace("_", "-")] = f


@figure
def competition_data():
    fig, ax = plt.subplots(figsize=(8.2, 2.7)); ax.axis("off"); ax.set_xlim(0, 13); ax.set_ylim(-.9, 2.9)
    def box(x, w, c, a, t, s):
        ax.add_patch(plt.Rectangle((x, 0), w, 1.5, facecolor=c, alpha=a, edgecolor=c, lw=1.5)); ax.text(x + w / 2, .95, t, ha="center", va="center"); ax.text(x + w / 2, .45, s, ha="center", va="center", fontsize=9)
    box(0, 7.6, BLUE, .22, "training rows", "features and answers"); box(8, 1.2, ORANGE, .45, "public", "20%"); box(9.2, 3.8, ORANGE, .18, "private", "80%"); ax.text(3.8, 1.85, "train.csv", ha="center", color=MUTED); ax.text(10.5, 1.85, "test.csv: features only", ha="center", color=MUTED); ax.text(3.8, -.45, "own validation", ha="center", fontsize=9.5); ax.text(8.6, -.45, "score at once", ha="center", fontsize=9.5); ax.text(11.2, -.45, "score after the end", ha="center", fontsize=9.5); return fig


@figure
def loss_concentration():
    r = np.random.default_rng(0); y = r.lognormal(5, .8, 20000); p = np.median(y) * np.exp(.5 * r.normal(size=20000)); fig, ax = plt.subplots(figsize=(6.8, 3.8)); q = np.arange(1, 20001) / 200
    for l, c, n, x in (((y - p) ** 2, ORANGE, "squared error", 7), (abs(y - p), BLUE, "absolute error", 21), ((np.log1p(y) - np.log1p(p)) ** 2, AQUA, "squared log error", 0)):
        s = np.cumsum(np.sort(l)[::-1]); s = 100 * s / s[-1]; ax.plot(q, s, color=c, lw=2.3)
        if x: k = np.searchsorted(q, x); ax.text(*((8, 96) if x == 7 else (30, 58)), n, va="center")
        else: k = np.searchsorted(q, 42); ax.annotate(n, (42, s[k]), (52, 76), va="center", arrowprops=dict(arrowstyle="-", color=MUTED, lw=.9))
    ax.set_xlim(0, 100); ax.set_ylim(0, 102); ax.set_xlabel("share of the cases in %, largest errors first"); ax.set_ylabel("share of the total error in %"); return fig


@figure
def id_leak():
    r = np.random.default_rng(0); n = 6000; c = np.repeat([0, 1, 2], [1500, 2500, 2000]); i = np.arange(n) * 3 + r.integers(0, 3, n); a = r.integers(20, 90, n); k = np.array([1.2, -1.5, -.2])[c] + .02 * (a - 55); y = r.random(n) < 1 / (1 + np.exp(-k)); w = 200; m = np.convolve(y, np.ones(w) / w, "valid"); fig, ax = plt.subplots(figsize=(7.4, 3.2)); ax.plot(i[w // 2:w // 2 + len(m)], 100 * m, color=BLUE, lw=1.9); ax.axhline(100 * y.mean(), color=MUTED, lw=1, ls="--"); ax.text(8200, 100 * y.mean() + 2, "mean of all rows", ha="center", color=MUTED)
    for x, t, h in ((2250, "first clinic", 84), (8200, "second clinic", 29), (15000, "third clinic", 57)): ax.text(x, h, t, ha="center")
    ax.set_ylim(0, 100); ax.set_xlabel("identifier"); ax.set_ylabel("positive cases in %"); return fig


@figure
def shake_up():
    fig, A = plt.subplots(1, 2, figsize=(8.4, 4)); r = np.random.default_rng(1); t = r.normal(0, .003, 1000)
    for ax, e, n in zip(A, (.0005, .005), ("small error", "large error")):
        a, b = [(-(t + r.normal(0, s, 1000))).argsort().argsort() + 1 for s in (e, e / 2)]; ax.plot(a, b, "o", color=BLUE, ms=3, alpha=.45, mew=0); k = a <= 10; ax.plot(a[k], b[k], "o", color=ORANGE, ms=5.5); ax.set_title(n, pad=18); ax.set_xlabel("public rank"); ax.set_xlim(-20, 1010); ax.set_ylim(-20, 1010); ax.set_aspect("equal"); ax.text(-5, 1030, "public top 10 in orange", va="bottom", fontsize=9, color=MUTED)
    A[0].set_ylabel("private rank"); return fig


@figure
def split_types():
    fig, A = plt.subplots(1, 3, figsize=(8.8, 3.1)); r = np.random.default_rng(3); R, K = 9, 22
    for ax, t in zip(A, ("random", "by time", "by customer")):
        ax.grid(False)
        for i in range(R):
            for k in range(K):
                if t == "random": u = r.random(); g = 2 if u < .25 else 1 if u < .45 else 0
                elif t == "by time": g = 2 if k > 16 else 1 if k > 12 else 0
                else: g = 2 if i in (1, 6) else 1 if i in (3, 8) else 0
                ax.add_patch(plt.Rectangle((k, i), .86, .8, color=(BLUE, AQUA, ORANGE)[g], alpha=(.35, .8, .8)[g], lw=0))
        ax.set_xlim(0, K); ax.set_ylim(0, R); ax.set_xticks([]); ax.set_yticks([]); ax.set_xlabel("time"); ax.set_title(t); [s.set_visible(False) for s in ax.spines.values()]
    A[0].set_ylabel("customers"); fig.legend(handles=[plt.Rectangle((0, 0), 1, 1, color=c, alpha=a) for c, a in ((BLUE, .35), (AQUA, .8), (ORANGE, .8))], labels=["training", "validation", "test file"], loc="lower center", ncol=3, frameon=False, bbox_to_anchor=(.5, 0)); [ax.set_xlabel("time\n\n") for ax in A]; return fig


@figure
def cv_vs_public():
    r = np.random.default_rng(0); k = 15; q = .850 + .012 * r.random(k); f = .030 * r.random(k); fig, A = plt.subplots(1, 2, figsize=(8.2, 3.7), sharey=True)
    for ax, g, t in zip(A, (0 * f, f), ("healthy", "misleading")):
        c = q + .012 + g + r.normal(0, .001, k); p = q + r.normal(0, .002, k); ax.plot(c, p, "o", color=BLUE, ms=7); x = np.array([.855, .895]); ax.plot(x, x, color=MUTED, lw=1, ls="--"); ax.set_title(t); ax.set_xlim(.857, .907); ax.set_ylim(.844, .868); ax.set_xlabel("own validation")
    A[0].set_ylabel("public score"); A[0].text(.8695, .8665, "equal scores", color=MUTED, ha="left"); return fig


@figure
def repeats_noise():
    m = np.arange(1, 26); fig, ax = plt.subplots(figsize=(7, 3.6))
    for s, c, n in ((.0030, ORANGE, "different folds"), (.0015, BLUE, "the same folds")): ax.plot(m, 1000 * s / np.sqrt(m), "o-", color=c, ms=4, lw=1.8); ax.text(25.4, 1000 * s / 5 + (.03 if s < .002 else .1), n, va="bottom")
    ax.axhline(.25, color=MUTED, lw=1, ls="--"); ax.text(1, .12, "needed to recognize a gain of 0.0005", color=MUTED, va="center", fontsize=9.5); ax.set_xlim(0, 31); ax.set_ylim(0, 3.2); ax.set_xticks([1, 5, 10, 15, 20, 25]); ax.set_xlabel("number of repetitions"); ax.set_ylabel("standard error × 1000"); return fig


@figure
def adversarial_scores():
    import pandas as pd
    from sklearn.ensemble import HistGradientBoostingClassifier
    from sklearn.model_selection import StratifiedKFold, cross_val_predict
    r = np.random.default_rng(0)
    def make(n, t): a = r.normal(45, 12, n); return np.column_stack([a, r.lognormal(7.5 + .06 * t, .4, n), r.normal(10 + 1.5 * t, 1, n), r.poisson(4, n), 30 + (.5 - .5 * t) * (a - 45) + r.normal(0, 8, n)])
    X = np.vstack([make(4000, 0), make(3000, 1)]); o = np.r_[np.zeros(4000), np.ones(3000)]; fig, A = plt.subplots(1, 2, figsize=(8.4, 3.4), sharey=True)
    for ax, c, t in zip(A, ([0, 1, 2, 3, 4], [0, 1, 3, 4]), ("all columns", "without the app version")):
        p = cross_val_predict(HistGradientBoostingClassifier(max_iter=60, max_leaf_nodes=8, random_state=0), X[:, c], o, cv=StratifiedKFold(5, shuffle=True, random_state=0), method="predict_proba")[:, 1]; b = np.linspace(0, 1, 31)
        for k, q, n in ((0, BLUE, "training rows"), (1, ORANGE, "test rows")): h, _ = np.histogram(p[o == k], b, density=True); ax.stairs(h, b, color=q, lw=2, fill=False); ax.stairs(h, b, color=q, alpha=.15, fill=True)
        ax.set_title(t); ax.set_xlabel('probability "test file"'); ax.set_xlim(0, 1)
    A[0].text(.15, 2.9, "training rows"); A[0].text(.62, 2.9, "test rows"); A[0].set_ylabel("density"); return fig


@figure
def weighted_fit():
    r = np.random.default_rng(2); f = lambda x: np.sin(1.5 * x) + .3 * x; a = r.normal(0, 1, 250); y = f(a) + .3 * r.normal(size=250); w = np.exp(-.5 * ((a - 1.2) / .8) ** 2 + .5 * a ** 2); g = np.linspace(-2.6, 3.4, 200); fig, (ax, bx) = plt.subplots(2, 1, figsize=(7.2, 4.9), sharex=True, height_ratios=[3, 1]); ax.scatter(a, y, s=12 * w / w.mean() + 3, color=MUTED, alpha=.35, lw=0); ax.plot(g, f(g), color=INK, lw=1.3, ls="--")
    for ww, c in ((None, BLUE), (np.sqrt(w), ORANGE)): k = np.polyfit(a, y, 1, w=ww); ax.plot(g, np.polyval(k, g), color=c, lw=2.3); v = np.polyval(k, -2.1 if ww is None else -1.9); ax.text(-2.55, np.polyval(k, -2.55) + (-.1 if ww is None else .12), "without weights" if ww is None else "with weights", va="top" if ww is None else "bottom")
    ax.text(2.95, f(2.95) - .1, "truth", ha="left", va="top"); ax.set_ylim(-2.6, 2.3); ax.set_ylabel("target"); d = lambda x, m, s: np.exp(-.5 * ((x - m) / s) ** 2) / s
    for m, s, c, n, x in ((0, 1, BLUE, "training data", -1.9), (1.2, .8, ORANGE, "test data", 2.45)): bx.fill_between(g, d(g, m, s), color=c, alpha=.3, lw=0); bx.text(x, .62, n, ha="center")
    bx.set_yticks([]); bx.grid(False); bx.set_xlabel("feature"); return fig


@figure
def baseline_ladder():
    n = ["constant", "best single column", "linear model", "boosting"]; v = [.5, .633, .679, .717]; fig, ax = plt.subplots(figsize=(7, 2.8)); y = np.arange(4)[::-1]; ax.hlines(y, .5, v, color=BLUE, lw=5, alpha=.35); ax.plot(v, y, "o", color=BLUE, ms=10)
    for a, b in zip(v, y): ax.text(a + .006, b, f"{a:.3f}", va="center")
    ax.set_yticks(y, n); ax.tick_params(axis="y", labelcolor=INK, length=0); ax.set_xlim(.495, .73); ax.set_ylim(-.6, 3.6); ax.set_xlabel("AUC"); ax.grid(axis="y", visible=False); return fig


@figure
def group_ratio():
    r = np.random.default_rng(0); L = r.lognormal(3.5, .8, 400); s = r.integers(0, 400, 12000); a = L[s] * r.lognormal(0, .5, 12000); u = np.log(a / L[s]); y = r.random(12000) < 1 / (1 + np.exp(2.5 - 1.8 * u)); m = np.bincount(s, a, 400) / np.bincount(s, minlength=400); fig, A = plt.subplots(1, 2, figsize=(8.4, 3.4), sharey=True)
    for ax, v, t, k in zip(A, (a, a / m[s]), ("amount", "amount / mean of the shop"), ((3, 400), (.15, 5))):
        b = np.geomspace(*k, 31)
        for q, c in ((~y, BLUE), (y, ORANGE)): h = np.histogram(v[q], b)[0] / q.sum(); ax.stairs(100 * h, b, color=c, lw=2); ax.stairs(100 * h, b, color=c, alpha=.15, fill=True)
        ax.set_xscale("log"); ax.set_xlabel(t)
    A[0].set_xticks([5, 20, 100, 400], ["5", "20", "100", "400"]); A[1].set_xticks([.2, .5, 1, 2, 5], ["0.2", "0.5", "1", "2", "5"]); [x.minorticks_off() for x in A]; A[0].set_ylabel("share of the orders in %"); A[1].text(.47, 7.4, "normal", ha="right"); A[1].text(2.1, 7.4, "fraudulent"); return fig


@figure
def count_effect():
    r = np.random.default_rng(0); n = 200000; w = r.random(n) < .15; b = np.where(w, r.integers(1000, 31000, n), r.zipf(1.6, n).clip(max=2000)); y = r.random(n) < 1 / (1 + np.exp(1.5 + 2.5 * w - .03 * r.integers(0, 24, n))); c = np.bincount(b)[b] / 10; e = [0, .35, 1.05, 3, 10, 100, 1000, 1e5]; n_ = ["1–3", "4–10", "11–30", "31–100", "101–1,000", "1,001–10,000", "over 10,000"]; v = [100 * y[(c > l) & (c <= h)].mean() for l, h in zip(e, e[1:])]; fig, ax = plt.subplots(figsize=(7.6, 3.3)); ax.bar(range(7), v, color=BLUE, width=.72); [ax.text(i, q + .5, f"{q:.0f}%", ha="center") for i, q in enumerate(v)]; ax.set_xticks(range(7), n_, fontsize=9.5); ax.set_xlabel("occurrences of the browser version"); ax.set_ylabel("click rate in %"); ax.grid(axis="x", visible=False); ax.set_ylim(0, 31); return fig


@figure
def past_windows():
    fig, ax = plt.subplots(figsize=(8, 2.9)); x = np.array([.4, 1.3, 2.9, 3.6, 5.2, 6.1, 6.6, 8.4, 9.3]); k = 6.1; ax.axis("off"); ax.set_xlim(-2.2, 10.2); ax.set_ylim(-.9, 3.6)
    for y, a, b, c, t in ((2.6, 0, 6.0, BLUE, "whole past"), (1.6, 3.9, 6.0, BLUE, "last 30 days"), (.6, 0, 10, ORANGE, "all rows")):
        ax.add_patch(plt.Rectangle((a, y - .3), b - a, .6, color=c, alpha=.16, lw=0)); ax.text(-.2, y, t, ha="right", va="center")
        for q in x: u = a <= q <= b and (q != k or c == ORANGE); ax.plot(q, y, "o", color=(c if u else "white"), mec=(c if u else MUTED), ms=8)
    ax.plot([k, k], [-.1, 3.2], color=INK, lw=1.4); ax.text(k, 3.3, "this order", ha="center"); ax.annotate("", (10.1, -.35), (0, -.35), arrowprops=dict(arrowstyle="-|>", color=MUTED)); ax.text(3, -.75, "past", ha="center", color=MUTED); ax.text(8.1, -.75, "future", ha="center", color=MUTED); return fig


@figure
def encoding_leak():
    import pandas as pd
    r = np.random.default_rng(1); n = 12000; c = r.integers(0, 4000, n); y = pd.Series((r.random(n) < .3).astype(int)); f = r.integers(0, 5, n); s = y.groupby(c); k = 10; p = y.mean(); a = (s.transform("sum") + k * p) / (s.transform("count") + k); b = np.zeros(n)
    for q in range(5): t = y[f != q].groupby(c[f != q]).agg(["sum", "count"]).reindex(c[f == q]).fillna(0).to_numpy(); b[f == q] = (t[:, 0] + k * p) / (t[:, 1] + k)
    fig, A = plt.subplots(1, 2, figsize=(8.4, 3.3), sharey=True); e = np.linspace(.16, .56, 21)
    for ax, v, t in zip(A, (a, b), ("computed with the own row", "computed in folds")):
        for q, col in ((0, BLUE), (1, ORANGE)): h = np.histogram(v[y == q], e)[0] / (y == q).sum(); ax.stairs(100 * h, e, color=col, lw=2); ax.stairs(100 * h, e, color=col, alpha=.15, fill=True)
        ax.set_title(t); ax.set_xlabel("encoded value")
    A[0].text(.17, 14.3, "target 0"); A[0].text(.43, 12, "target 1"); A[0].set_ylabel("share of the rows in %"); return fig


@figure
def missing_blocks():
    r = np.random.default_rng(3); M = np.column_stack([np.repeat((r.random(60) < s)[:, None], k, 1) for k, s in ((5, .15), (8, .35), (3, .6))]); p = r.permutation(16); fig, A = plt.subplots(1, 2, figsize=(8, 3.7), sharey=True)
    for ax, m, t in zip(A, (M[:, p], M), ("columns as given", "columns sorted by pattern")): ax.imshow(np.where(m[..., None], np.array([.15, .49, .88]), np.array([.93, .94, .95])), aspect="auto", interpolation="nearest"); ax.set_title(t); ax.grid(False); ax.set_xlabel("columns"); ax.set_xticks([]); ax.set_yticks([]); [ax.axvline(x - .5, color="white", lw=1) for x in range(1, 16)]
    A[0].set_ylabel("rows"); return fig


@figure
def entity_keys():
    P = ((100, .10), (100, .48), (6, .38), (100, .64)); fig, ax = plt.subplots(figsize=(6.8, 3.9)); n = ["bank", "bank + region", "bank + region + age", "bank + region + first day"]; o = [(-8, 9, "right"), (-8, 9, "right"), (9, 0, "left"), (-9, 9, "right")]
    for (x, y), t, (a, b, h) in zip(P, n, o): g = t.endswith("day"); ax.plot(x, y, "o", color=ORANGE if g else BLUE, ms=10); ax.annotate(t, (x, y), (a, b), textcoords="offset points", ha=h, va="center")
    ax.set_xlim(0, 105); ax.set_ylim(0, .75); ax.set_xlabel("rows with partners in %"); ax.set_ylabel("agreement of the targets"); return fig


@figure
def block_ablation():
    n = ["ratios", "group", "group copy", "random"]; a = [87, 363, 271, -261]; b = [250, 106, -13, -33]; fig, A = plt.subplots(1, 2, figsize=(8.4, 3.1), sharey=True)
    for ax, v, t in zip(A, (a, b), ("gain when added to the original columns", "loss when left out of the full set")):
        ax.barh(range(4), np.array(v) / 1e4, color=[BLUE if q > 0 else ORANGE for q in v], height=.55); ax.axvline(0, color=INK, lw=1); ax.set_title(t, fontsize=10.5); ax.grid(axis="y", visible=False); ax.set_xlim(-.05, .05); ax.set_xlabel("difference of the AUC")
        for i, q in enumerate(v): ax.text(q / 1e4 + (.0012 if q > 0 else -.0012), i, f"{q / 1e4:+.3f}".replace("-", "−"), va="center", ha="left" if q > 0 else "right")
    A[0].set_yticks(range(4), n); A[0].invert_yaxis(); return fig


@figure
def average_error():
    fig, ax = plt.subplots(figsize=(7.2, 3.7)); M = np.arange(1, 21)
    for r in (0, .5, .9, .99): v = np.sqrt(r + (1 - r) / M); ax.plot(M, v, "-o", color=BLUE, ms=4, lw=2); ax.text(20.4, v[-1] + (.012 if r == .99 else -.012 if r == .9 else 0), f"correlation {r:g}", va="center")
    ax.set_xlim(.5, 25); ax.set_ylim(0, 1.05); ax.set_xticks([1, 5, 10, 15, 20]); ax.set_xlabel("number of models M"); ax.set_ylabel("error relative to one model"); return fig


@figure
def blend_curve():
    from sklearn.ensemble import HistGradientBoostingRegressor as H; from sklearn.neural_network import MLPRegressor as N; from sklearn.model_selection import KFold
    r = np.random.default_rng(0); X = r.normal(size=(9000, 8)); y = 1.5 * X[:, 0] + np.sin(2 * X[:, 1]) + X[:, 2] * X[:, 3] + .7 * (X[:, 4] > .5) + .8 * r.normal(size=9000); n = 2000; P = np.zeros((n, 2)); T = np.zeros((7000, 2))
    for j, m in enumerate((H(max_iter=220, learning_rate=.05, max_leaf_nodes=6, random_state=0), N(hidden_layer_sizes=(40,), alpha=3., max_iter=250, random_state=0))):
        for a, b in KFold(5, shuffle=True, random_state=0).split(X[:n]): m.fit(X[a], y[a]); P[b, j] = m.predict(X[b]); T[:, j] += m.predict(X[n:]) / 5
    g = np.linspace(0, 1, 51); fig, ax = plt.subplots(figsize=(7, 3.7))
    for Q, t, c, s, d in ((P, y[:n], BLUE, "validation rows", 0), (T, y[n:], ORANGE, "test rows", 0)):
        e = np.array([np.sqrt(np.mean((Q @ [1 - q, q] - t) ** 2)) for q in g]); ax.plot(g, e, color=c, lw=2.3); k = e.argmin(); ax.plot(g[k], e[k], "o", color=c, ms=9); ax.text(1.02, e[-1] + d, s, va="center")
    ax.set_xlabel("weight of the network"); ax.set_ylabel("RMSE"); ax.set_ylim(.92, 1.08); ax.set_xlim(-.03, 1.24); ax.set_xticks([0, .2, .4, .6, .8, 1], ["0\nboosting alone", "0.2", "0.4", "0.6", "0.8", "1\nnetwork alone"]); return fig


@figure
def rank_scale():
    r = np.random.default_rng(0); n = 20000; y = r.integers(0, 2, n); sg = lambda z: 1 / (1 + np.exp(-z)); a = sg(.3 * (1.3 * (y - .5) + r.normal(size=n))); b = sg(4 * (1.0 * (y - .5) + r.normal(size=n))); q = lambda p: (np.argsort(np.argsort(p)) + 1) / n; fig, A = plt.subplots(1, 2, figsize=(8.4, 3.2), sharey=True); e = np.linspace(0, 1, 26)
    for ax, u, t in zip(A, ((a, b), (q(a), q(b))), ("probabilities", "ranks")):
        for v, c in zip(u, (BLUE, ORANGE)): h = np.histogram(v, e)[0] / n * 100; ax.stairs(h, e, color=c, lw=2.2); ax.stairs(h, e, color=c, alpha=.15, fill=True)
        ax.set_title(t); ax.set_xlabel("prediction")
    A[0].set_ylabel("share of the rows in %"); A[0].text(.5, 18.5, "timid model", ha="center"); A[0].text(.07, 21, "extreme model"); A[1].text(.5, 6, "both models", ha="center"); return fig


@figure
def stacking_scheme():
    fig, ax = plt.subplots(figsize=(8.6, 3.9)); ax.axis("off"); ax.set_xlim(0, 12.4); ax.set_ylim(-2.1, 6.1); R = plt.Rectangle
    for c in range(5):
        for i in range(5): h = i == c; ax.add_patch(R((.1 + 1.05 * c, 4 - i), .85, .88, color=ORANGE if h else BLUE, alpha=.9 if h else .25, lw=0))
        ax.add_patch(R((.1 + 1.05 * c, -1.5), .85, .88, color=MUTED, alpha=.3, lw=0)); ax.text(.52 + 1.05 * c, 5.1, f"model {c + 1}", ha="center", fontsize=10)
    for i in range(5): ax.add_patch(R((7.5, 4 - i), .95, .88, color=ORANGE, alpha=.9, lw=0)); ax.text(7.97, 4.44 - i, f"fold {i + 1}", ha="center", va="center", fontsize=9.5)
    ax.add_patch(R((7.5, -1.5), .95, .88, color=MUTED, alpha=.3, lw=0)); ax.text(7.97, -1.06, "mean", ha="center", va="center", fontsize=9.5); ax.text(7.97, 5.1, "new column", ha="center", fontsize=10)
    for y in (2.4, -1.06): ax.annotate("", (7.3, y), (5.5, y), arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.3))
    ax.text(6.4, 2.65, "predict", ha="center", fontsize=10); ax.text(6.4, -.8, "predict", ha="center", fontsize=10); ax.text(8.75, 2.44, "training table of\nthe second level", va="center"); ax.text(8.75, -1.06, "test table of\nthe second level", va="center"); ax.text(2.67, -1.88, "test rows", ha="center", va="center", fontsize=10); ax.text(2.7, 5.75, "light: trained on, dark: predicted", ha="center", fontsize=10, color=MUTED); return fig


@figure
def climbing_steps():
    from sklearn.metrics import roc_auc_score as auc
    rng = np.random.default_rng(0); r = np.random.default_rng(7); M = 80; fam = r.integers(0, 8, M); fe = r.uniform(.5, 1.3, 8); oe = r.uniform(.2, .9, M); oe[:30] *= 4
    def col(y): s = y + .6 * rng.normal(size=len(y)); h = fe * rng.normal(size=(len(y), 8)); return s[:, None] + h[:, fam] + oe * rng.normal(size=(len(y), M))
    y = rng.integers(0, 2, 1500); t = rng.integers(0, 2, 40000); P, T = col(y), col(t); c, p, q, v, w = [], np.zeros(1500), np.zeros(40000), [], []
    for k in range(30): a = [auc(y, p + P[:, j]) for j in range(M)]; j = int(np.argmax(a)); p += P[:, j]; q += T[:, j]; v.append(a[j]); w.append(auc(t, q))
    fig, ax = plt.subplots(figsize=(7.2, 3.6)); x = np.arange(1, 31); ax.plot(x, v, "-o", color=BLUE, ms=4); ax.plot(x, w, "-o", color=ORANGE, ms=4); ax.text(30.6, v[-1], "validation", va="center"); ax.text(30.6, w[-1], "test", va="center"); ax.set_xlim(0, 35.5); ax.set_xticks([1, 5, 10, 15, 20, 25, 30]); ax.set_xlabel("step"); ax.set_ylabel("AUC of the blend"); return fig


@figure
def pseudo_border():
    from sklearn.linear_model import LogisticRegression as L
    r = np.random.default_rng(386); mk = lambda n: (lambda y: (np.column_stack([r.normal(1.9 * (2 * y - 1), .8), r.normal(0, 1.6, n)]), y))(r.permutation(np.arange(n) % 2)); X, y = mk(6); U, _ = mk(400); m = L(alpha=1.).fit(X, y); p = m.decision_function(U); k = np.argsort(-abs(p))[:200]; q = np.full(400, 2); q[k] = p[k] > 0; m2 = L(alpha=1.).fit(np.vstack([X, U[k]]), np.r_[y, p[k] > 0]); fig, A = plt.subplots(1, 2, figsize=(8.4, 3.7), sharey=True)
    def line(ax, m, **k): w, b = m.coef_[0], m.intercept_[0]; v = np.array([-5, 5]); ax.plot(-(b + w[1] * v) / w[0], v, **k)
    for i, ax in enumerate(A):
        if i: [ax.scatter(*U[q == c].T, s=10, color=k, alpha=a, lw=0) for c, k, a in ((0, BLUE, .5), (1, ORANGE, .5), (2, MUTED, .28))]
        else: ax.scatter(*U.T, s=9, color=MUTED, alpha=.28, lw=0)
        for c, k in ((0, BLUE), (1, ORANGE)): ax.scatter(*X[y == c].T, s=62, color=k, edgecolor="white", lw=1.2, zorder=3)
        line(ax, m, color=INK, lw=2 if not i else 1.3, ls="-" if not i else "--"); ax.set_xlim(-5, 5); ax.set_ylim(-5, 5)
    line(A[1], m2, color=INK, lw=2); A[0].set_title("six labels"); A[1].set_title("with labels for the surest half"); A[0].set_ylabel("second feature"); [a.set_xlabel("first feature") for a in A]; return fig


@figure
def f1_threshold():
    r = np.random.default_rng(0); y = (r.random(400000) < .1).astype(int); p = 1 / (1 + np.exp(-(1.5 * (1.5 * y + r.normal(size=len(y))) + np.log(1 / 9) - 1.125))); t = np.linspace(.005, .9, 180); f = np.array([2 * y[p > c].sum() / ((p > c).sum() + y.sum()) for c in t]); k = f.argmax(); fig, ax = plt.subplots(figsize=(7, 3.6)); ax.plot(t, f, color=BLUE, lw=2.4); h = f[k] / 2; g = np.interp(.5, t, f)
    ax.plot(h, np.interp(h, t, f), "o", color=ORANGE, ms=9); ax.plot(.5, g, "o", color=INK, ms=7); ax.text(h, f[k] + .03, f"best F1 {f[k]:.2f} at {h:.2f}", ha="center"); ax.text(.52, g + .01, f"{g:.2f} at 0.5"); ax.set_ylim(0, .6); ax.set_xlim(0, .92); ax.set_xlabel("threshold"); ax.set_ylabel("F1 score"); return fig


@figure
def rounds_size():
    import lightgbm as lgb
    r = np.random.default_rng(0); tb = lambda n: (lambda X: (X, (r.random(n) < 1 / (1 + np.exp(-(X[:, 0] + X[:, 1] * X[:, 2] + np.sin(2 * X[:, 3]) + .5 * X[:, 4:8].sum(1))))).astype(int)))(r.normal(size=(n, 12))); fig, ax = plt.subplots(figsize=(7.4, 3.6))
    for n, c in ((2000, BLUE), (8000, ORANGE)):
        e = []
        for s in range(5): (X, y), (V, v) = tb(n), tb(10000); m = lgb.LGBMClassifier(n_estimators=700, learning_rate=.05, num_leaves=12, subsample=.7, subsample_freq=1, colsample_bytree=.6, random_state=s, n_jobs=4, verbose=-1).fit(X, y, eval_X=V, eval_y=v, eval_metric="binary_logloss"); e.append(m.evals_result_["valid_0"]["binary_logloss"])
        e = np.mean(e, 0); k = e.argmin(); x = np.arange(1, 701); ax.plot(x, e, color=c, lw=2.3); ax.plot(x[k], e[k], "o", color=c, ms=9); ax.text(708, e[-1], f"{n:,} rows", va="center")
    ax.set_xlim(0, 830); ax.set_xticks(range(0, 701, 100)); ax.set_ylim(.49, .64); ax.set_xlabel("boosting rounds"); ax.set_ylabel("log loss on new rows"); return fig


@figure
def submission_check():
    r = np.random.default_rng(0); s = r.normal(size=600); sg = lambda z: 1 / (1 + np.exp(-1.4 * z)); a = sg(s + .12 * r.normal(size=600)); b = sg(s + .12 * r.normal(size=600)); fig, A = plt.subplots(1, 2, figsize=(7.6, 3.6), sharey=True)
    for ax, v, t, c in ((A[0], b, "new model", BLUE), (A[1], r.permutation(b), "wrong order of the rows", ORANGE)): ax.scatter(a, v, s=12, color=c, alpha=.6, lw=0); ax.set_title(f"{t}\ncorrelation {np.corrcoef(a, v)[0, 1]:.2f}".replace("-", "−"), fontsize=11); ax.set_xlabel("last good file"); ax.set_xlim(0, 1); ax.set_ylim(0, 1)
    A[0].set_ylabel("new file"); return fig


@figure
def second_file():
    from scipy.stats import norm
    r = np.linspace(0, .9999, 400); s = np.sqrt(2 * (1 - r)); fig, ax = plt.subplots(figsize=(7.2, 3.6))
    for d, c, t, x in ((0, BLUE, "equally good", .42), (.5, ORANGE, "worse by 0.5 σ", .3), (1, AQUA, "worse by 1 σ", .2)): g = s * norm.pdf(d / s) - d * norm.cdf(-d / s); ax.plot(r, g, color=c, lw=2.3); ax.text(x, np.interp(x, r, g) + .025, t)
    ax.set_xlim(0, 1); ax.set_ylim(0, .62); ax.set_xlabel("correlation of the private scores"); ax.set_ylabel("expected gain in σ"); return fig


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name in sys.argv[1:] or FIGS:
        fig = FIGS[name](); fig.tight_layout(); fig.savefig(OUT / f"{name}.png", dpi=160, facecolor="white"); plt.close(fig); print(name)
