#!/usr/bin/env python3
"""Draw the explanatory figures of the Data Wrangling & EDA course.

    python tools/figures/data_wrangling_eda.py            # all figures
    python tools/figures/data_wrangling_eda.py tidy-table # only these

Files go to web/public/figures/data-wrangling-eda/<name>.png. Names describe the picture, not the
chapter number, so renumbering a course never breaks a link.
"""
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

OUT = Path(__file__).resolve().parents[2] / "web/public/figures/data-wrangling-eda"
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
    return f


@figure
def ordinal_recoding():
    fig, axes = plt.subplots(1, 2, figsize=(8.6, 2.9), width_ratios=[1, 1.5])
    for ax, c, t in ((axes[0], [1, 2, 3, 4, 5], "codes 1, 2, 3, 4, 5"), (axes[1], [1, 2, 3, 4, 10], "codes 1, 2, 3, 4, 10")):
        for y, r, n in ((1, [3, 3, 3, 3], "product A"), (0, [2, 2, 2, 5], "product B")):
            v = np.array([c[k - 1] for k in r]); s = {}
            for q in v: s[q] = s.get(q, 0) + 1; ax.scatter(q, y + (s[q] - 1) * .15 - .2, s=70, color=BLUE, zorder=3)
            m = v.mean(); ax.plot([m, m], [y - .33, y + .45], color=ORANGE, lw=2.4, zorder=4); ax.text(m + .12, y + .4, f"mean {m:g}", color=INK, fontsize=10, va="center")
        ax.set_ylim(-.5, 1.65); ax.set_yticks([0, 1], ["product B", "product A"] if ax is axes[0] else ["", ""]); ax.set_xticks(c); ax.set_xlim(.5, c[-1] + .8); ax.set_title(t); ax.grid(axis="y", visible=False)
    return fig


@figure
def encoding_bytes():
    fig, ax = plt.subplots(figsize=(7.4, 2.9)); ax.axis("off"); ax.set_xlim(-2.1, 5.1); ax.set_ylim(-.3, 3.1)
    b = [67, 97, 102, 195, 169]; u = [(0, 1, "C"), (1, 1, "a"), (2, 1, "f"), (3, 2, "é")]; l = ["C", "a", "f", "Ã", "©"]
    for i, v in enumerate(b): ax.add_patch(plt.Rectangle((i + .04, 1.1), .92, .8, color="#e9ecef")); ax.text(i + .5, 1.5, str(v), ha="center", va="center", color=INK, fontsize=13)
    for i, w, c in u: ax.add_patch(plt.Rectangle((i + .04, 2.2), w - .08, .8, color="#cfe1f8")); ax.text(i + w / 2, 2.6, c, ha="center", va="center", color=INK, fontsize=16)
    for i, c in enumerate(l): ax.add_patch(plt.Rectangle((i + .04, 0), .92, .8, color="#fbd9c6" if i > 2 else "#cfe1f8")); ax.text(i + .5, .4, c, ha="center", va="center", color=INK, fontsize=16)
    for y, t in ((2.6, "read as UTF-8"), (1.5, "bytes in the file"), (.4, "read as Latin-1")): ax.text(-.2, y, t, ha="right", va="center", color=INK, fontsize=11.5)
    return fig


@figure
def sentinel_spike():
    r = np.random.default_rng(0); a = np.where(r.random(1000) < .05, 99, 18 + r.gamma(4, 5.5, 1000)).round().clip(18, 99).astype(int); v, c = np.unique(a, return_counts=True); fig, ax = plt.subplots(figsize=(7.2, 3.2)); ax.bar(v[v != 99], c[v != 99], width=.85, color=BLUE); ax.bar(99, c[-1], width=.85, color=ORANGE); ax.grid(axis="x", visible=False); ax.set_xlabel("recorded age"); ax.set_ylabel("persons"); label(ax, (97.5, c[-1] - 3), "code 99:\nno answer", ha="right", va="top"); return fig


@figure
def rounded_answers():
    import statsmodels.api as sm
    d = sm.datasets.fair.load_pandas().data; fig, axes = plt.subplots(1, 2, figsize=(9, 3.2))
    for ax, c, t in zip(axes, ("age", "children"), ("age in years", "number of children")):
        v = d[c].value_counts().sort_index(); ax.bar(v.index, v.values, width=.9 if c == "age" else .2, color=BLUE); ax.grid(axis="x", visible=False); ax.set_xlabel(t); ax.set_xticks(v.index, [f"{x:g}" for x in v.index])
    axes[0].set_ylabel("respondents"); return fig


@figure
def tidy_table():
    import statsmodels.api as sm
    d = sm.datasets.elnino.load_pandas().data; m = ["JAN", "FEB", "MAR"]; C = ["#cfe1f8", "#fbd9c6", "#c9f0e5"]; fig, ax = plt.subplots(figsize=(8.8, 3.3)); ax.axis("off"); ax.set_xlim(-.1, 10.4); ax.set_ylim(-.1, 7.2)
    def cell(x, y, t, c="white", w=1.1, b=False): ax.add_patch(plt.Rectangle((x, y), w, .9, facecolor=c, edgecolor="#c8ccd1", lw=.8)); ax.text(x + w / 2, y + .45, t, ha="center", va="center", color=INK, fontsize=11, fontweight="bold" if b else "normal")
    for k, h in enumerate(["year"] + m): cell(k * 1.1, 4.6, h, "#eef0f3", b=True)
    for i in range(2):
        cell(0, 3.7 - .9 * i, str(int(d.YEAR[i])))
        for k, q in enumerate(m): cell((k + 1) * 1.1, 3.7 - .9 * i, f"{d[q][i]:.1f}", C[k])
    for k, h in enumerate(("year", "month", "temp")): cell(6.6 + k * 1.2, 6.1, h, "#eef0f3", 1.2, True)
    r = 0
    for i in range(2):
        for k, q in enumerate(m): cell(6.6, 5.2 - .9 * r, str(int(d.YEAR[i])), w=1.2); cell(7.8, 5.2 - .9 * r, q, C[k], 1.2); cell(9, 5.2 - .9 * r, f"{d[q][i]:.1f}", C[k], 1.2); r += 1
    ax.annotate("", xy=(6.3, 3.75), xytext=(4.75, 3.75), arrowprops=dict(arrowstyle="-|>", color=MUTED, lw=1.6)); ax.text(5.5, 4.0, "melt", ha="center", color=INK, fontsize=11.5); return fig


@figure
def join_fanout():
    fig, ax = plt.subplots(figsize=(8.4, 3)); ax.axis("off"); ax.set_xlim(0, 11); ax.set_ylim(-.2, 4.9)
    def cell(x, y, t, w, c="white", b=False): ax.add_patch(plt.Rectangle((x, y), w, .8, facecolor=c, edgecolor="#c8ccd1", lw=.8, zorder=3)); ax.text(x + w / 2, y + .4, t, ha="center", va="center", color=INK, fontsize=11, zorder=4, fontweight="bold" if b else "normal")
    K = {1: "#cfe1f8", 2: "#c9f0e5", 3: "#eef0f3", 4: "#fbd9c6"}; L = [(1, 100), (2, 50), (3, 80)]; R = [(1, 60), (1, 40), (2, 50), (4, 30)]
    cell(0, 3.6, "order", 1, "#eef0f3", True); cell(1, 3.6, "value", 1, "#eef0f3", True); cell(4, 3.6, "order", 1, "#eef0f3", True); cell(5, 3.6, "paid", 1, "#eef0f3", True)
    for i, (k, v) in enumerate(L): cell(0, 2.8 - .8 * i, str(k), 1, K[k]); cell(1, 2.8 - .8 * i, str(v), 1)
    for i, (k, v) in enumerate(R): cell(4, 2.8 - .8 * i, str(k), 1, K[k]); cell(5, 2.8 - .8 * i, str(v), 1)
    for a, b in ((0, 0), (0, 1), (1, 2)): ax.plot([2, 4], [3.2 - .8 * a, 3.2 - .8 * b], color=BLUE, lw=1.8)
    for j, h in enumerate(("order", "value", "paid")): cell(7.8 + j, 3.6, h, 1, "#eef0f3", True)
    for i, (k, v, p) in enumerate(((1, 100, "60"), (1, 100, "40"), (2, 50, "50"), (3, 80, "–"))): cell(7.8, 2.8 - .8 * i, str(k), 1, K[k]); cell(8.8, 2.8 - .8 * i, str(v), 1); cell(9.8, 2.8 - .8 * i, p, 1)
    for x, t in ((1, "orders"), (5, "payments"), (9.3, "left join")): ax.text(x, 4.6, t, ha="center", color=INK, fontsize=11.5)
    ax.annotate("", xy=(7.6, 2.4), xytext=(6.25, 2.4), arrowprops=dict(arrowstyle="-|>", color=MUTED, lw=1.5)); return fig


@figure
def edit_distance():
    a, b = "meier", "mayer"; D = np.zeros((6, 6), int); D[0] = range(6); D[:, 0] = range(6)
    for i in range(1, 6):
        for j in range(1, 6): D[i, j] = min(D[i - 1, j - 1] + (a[i - 1] != b[j - 1]), D[i - 1, j] + 1, D[i, j - 1] + 1)
    fig, ax = plt.subplots(figsize=(4.3, 4.1)); ax.axis("off"); ax.set_xlim(-1.1, 6.05); ax.set_ylim(-.05, 7.1)
    for i in range(6):
        for j in range(6): ax.add_patch(plt.Rectangle((j, 5 - i), .94, .94, color="#cfe1f8" if i == j else "#f1f3f5")); ax.text(j + .47, 5.47 - i, str(D[i, j]), ha="center", va="center", color=INK, fontsize=13)
    for k in range(5): ax.text(-.5, 4.47 - k, a[k], ha="center", va="center", color=INK, fontsize=14); ax.text(k + 1.47, 6.5, b[k], ha="center", va="center", color=INK, fontsize=14)
    return fig


@figure
def missing_mechanisms():
    r = np.random.default_rng(0); n = 20000; age = r.normal(50, 12, n); y = 95 + .6 * age + r.normal(0, 9, n); s = lambda v: 1 / (1 + np.exp(-v)); fig, axes = plt.subplots(1, 3, figsize=(10, 3), sharey=True); g = np.linspace(85, 165, 41)
    for ax, p, t in zip(axes, (np.full(n, .5), s((50 - age) / 5), s((y - 125) / 5)), ("completely at random", "depends on age (observed)", "depends on the value itself")):
        o = r.random(n) > p; ax.hist(y, g, color="#dfe4ea"); ax.hist(y[o], g, color=BLUE); ax.axvline(y.mean(), color=MUTED, lw=1.6, ls=(0, (4, 3))); ax.axvline(y[o].mean(), color=ORANGE, lw=2); ax.set_title(t); ax.set_xlabel("blood pressure"); ax.grid(axis="x", visible=False); ax.set_xlim(85, 165)
    axes[0].set_ylabel("patients"); label(axes[0], (137, 950), "all values", fontsize=10); label(axes[0], (135, 420), "observed", fontsize=10); return fig


@figure
def imputation_methods():
    r = np.random.default_rng(3); n = 260; x = r.normal(0, 1, n); y = 2 + x + r.normal(0, 1, n); s = r.random(n) > 1 / (1 + np.exp(-2 * x)); b, a = np.polyfit(x[s], y[s], 1); sd = (y[s] - a - b * x[s]).std(ddof=2); q = x[~s]; fig, axes = plt.subplots(1, 3, figsize=(10, 3.3), sharey=True, sharex=True)
    for ax, v, t in zip(axes, (np.full(len(q), y[s].mean()), a + b * q, a + b * q + r.normal(0, sd, len(q))), ("mean", "regression", "regression + noise")): ax.scatter(x[s], y[s], s=15, color=BLUE, alpha=.75, lw=0); ax.scatter(q, v, s=15, color=ORANGE, alpha=.9, lw=0); ax.set_title(t); ax.set_xlabel("x")
    axes[0].set_ylabel("y"); return fig


@figure
def outlier_limits():
    r = np.random.default_rng(0); s = np.r_[r.normal(10, 1, 40), [25, 26, 27, 28, 29, 30]]; m, d = s.mean(), s.std(ddof=1); q1, q3 = np.quantile(s, [.25, .75]); fig, ax = plt.subplots(figsize=(8.2, 2.5)); j = np.random.default_rng(1).uniform(-.22, .22, 46); ax.scatter(s[:40], j[:40], s=26, color=BLUE, alpha=.8, lw=0, zorder=3); ax.scatter(s[40:], j[40:], s=32, color=ORANGE, zorder=3, lw=0)
    for y, a, b, c, t in ((.95, m - 3 * d, m + 3 * d, MUTED, "mean ± 3 standard deviations"), (.6, q1 - 1.5 * (q3 - q1), q3 + 1.5 * (q3 - q1), BLUE, "box-plot fences")): ax.plot([a, b], [y, y], color=c, lw=3, solid_capstyle="butt"); ax.plot([a, a, np.nan, b, b], [y - .09, y + .09, np.nan, y - .09, y + .09], color=c, lw=2); ax.text(b + .5, y, t, va="center", color=INK, fontsize=10.5)
    ax.set_ylim(-.4, 1.2); ax.set_xlim(-8, 50); ax.set_yticks([]); ax.grid(axis="y", visible=False); ax.set_xlabel("value"); return fig


@figure
def mahalanobis_body():
    r = np.random.default_rng(0); h = r.normal(172, 9, 500); w = 70 + .9 * (h - 172) + r.normal(0, 7, 500); B = np.r_[np.c_[h, w], [[190, 50]]]; C = np.cov(B.T); m = B.mean(0); L = np.linalg.cholesky(C); t = np.linspace(0, 2 * np.pi, 200); E = m[:, None] + 13.8**.5 * L @ np.array([np.cos(t), np.sin(t)]); fig, ax = plt.subplots(figsize=(5.8, 4.6)); ax.scatter(h, w, s=14, color=BLUE, alpha=.6, lw=0); ax.plot(*E, color=MUTED, lw=1.6, ls=(0, (4, 3))); ax.scatter(190, 50, s=70, color=ORANGE, zorder=5)
    ax.set_xlim(132, 212); ax.set_ylim(22, 118); ax.plot([h.min(), h.max()], [23.2, 23.2], color="#9aa0a6", lw=5, solid_capstyle="butt"); ax.plot([132.9, 132.9], [w.min(), w.max()], color="#9aa0a6", lw=5, solid_capstyle="butt"); label(ax, (192, 47), "190 cm, 50 kg", va="top", ha="center"); ax.set_xlabel("height in cm"); ax.set_ylabel("weight in kg"); return fig


@figure
def histogram_bins():
    import statsmodels.api as sm
    x = sm.datasets.engel.load_pandas().data.income; fig, axes = plt.subplots(1, 3, figsize=(10, 2.9))
    for ax, b in zip(axes, (5, 25, 150)): ax.hist(x, b, color=BLUE, edgecolor="white", lw=.8 if b < 100 else 0); ax.set_title(f"{b} bins"); ax.set_xlabel("income in francs"); ax.grid(axis="x", visible=False); ax.set_xlim(0, 5100)
    axes[0].set_ylabel("households"); return fig


@figure
def ecdf_iris():
    from sklearn.datasets import load_iris
    d = load_iris(); p = d.data[:, 2]; fig, (a, b) = plt.subplots(1, 2, figsize=(9.4, 3.3)); a.hist(p, np.arange(.9, 7.2, .2), color="#9aa7b5", edgecolor="white", lw=.8); a.grid(axis="x", visible=False); a.set_xlabel("petal length in cm"); a.set_ylabel("flowers")
    for k, c, xy in ((0, BLUE, (1.95, .5)), (1, ORANGE, (2.35, .2)), (2, AQUA, (5.95, .5))): v = np.sort(p[d.target == k]); b.step(np.r_[.8, v, 7.1], np.r_[0, np.arange(1, 51) / 50, 1], where="post", color=c, lw=2.2); label(b, xy, d.target_names[k])
    b.set_xlim(.8, 7.1); b.set_ylim(0, 1.02); b.set_xlabel("petal length in cm"); b.set_ylabel("share of flowers"); return fig


@figure
def engel_scatter():
    import statsmodels.api as sm
    d = sm.datasets.engel.load_pandas().data; x, y = d.income, d.foodexp; fig, (a, b) = plt.subplots(1, 2, figsize=(9.6, 3.7))
    for ax in (a, b): ax.scatter(x, y, s=16, color=BLUE, alpha=.6, lw=0); ax.set_xlabel("income in francs")
    a.set_ylabel("expenditure on food in francs"); a.set_xlim(0, 5200); a.set_ylim(0, 2200); s, i = np.polyfit(np.log(x), np.log(y), 1); g = np.array([360, 5200]); b.plot(g, np.exp(i) * g**s, color=ORANGE, lw=2); b.set_xscale("log"); b.set_yscale("log"); t = [400, 1000, 2000, 5000]; b.set_xticks(t, t); u = [250, 500, 1000, 2000]; b.set_yticks(u, u); b.minorticks_off(); a.set_title("ordinary scales"); b.set_title("logarithmic scales"); return fig


@figure
def iris_simpson():
    from sklearn.datasets import load_iris
    d = load_iris(); x, y = d.data[:, 0], d.data[:, 1]; r = np.random.default_rng(0); fig, ax = plt.subplots(figsize=(6.4, 4)); g = np.array([x.min(), x.max()]); s, i = np.polyfit(x, y, 1); ax.plot(g, i + s * g, color=MUTED, lw=2, ls=(0, (4, 3)))
    for k, c, xy in ((0, BLUE, (4.35, 4.05)), (1, ORANGE, (4.95, 2.02)), (2, AQUA, (7.1, 3.45))): m = d.target == k; ax.scatter(x[m] + r.uniform(-.03, .03, 50), y[m] + r.uniform(-.03, .03, 50), s=18, color=c, alpha=.65, lw=0); q = np.array([x[m].min(), x[m].max()]); s, i = np.polyfit(x[m], y[m], 1); ax.plot(q, i + s * q, color=c, lw=2.4); label(ax, xy, d.target_names[k])
    label(ax, (7.35, 2.72), "all"); ax.set_xlabel("sepal length in cm"); ax.set_ylabel("sepal width in cm"); return fig


@figure
def affairs_by_rating():
    import statsmodels.api as sm
    d = sm.datasets.fair.load_pandas().data; g = (d.affairs > 0).groupby(d.rate_marriage.astype(int)).agg(["mean", "size"]); se = 1.96 * np.sqrt(g["mean"] * (1 - g["mean"]) / g["size"]); fig, ax = plt.subplots(figsize=(6.2, 3.5)); ax.bar(g.index, 100 * g["mean"], width=.62, color=BLUE); ax.errorbar(g.index, 100 * g["mean"], 100 * se, fmt="none", color=INK, capsize=4, lw=1.3)
    for k, m, s in zip(g.index, g["mean"], se): ax.text(k, 100 * (m + s) + 2, f"{100 * m:.0f}%", ha="center", color=INK, fontsize=11)
    ax.set_xticks(g.index, [f"{k}\n(n = {n:,})" for k, n in zip(g.index, g["size"])]); ax.set_ylim(0, 95); ax.grid(axis="x", visible=False); ax.set_xlabel("rating of the marriage, from 1 (very poor) to 5 (very good)"); ax.set_ylabel("share with an affair in %"); return fig


@figure
def correlation_shapes():
    from scipy import stats
    r = np.random.default_rng(8); x = r.normal(0, 1, 60); e = r.normal(0, 1, 60); o = np.random.default_rng(1).normal(0, 1, 60); D = [("linear", x, x + .55 * e), ("increasing curve", x, np.exp(1.7 * x + .2 * e)), ("one outlier", np.r_[x[1:], 9], np.r_[o[1:], 9]), ("parabola", x, x**2 + .25 * e)]; fig, axes = plt.subplots(1, 4, figsize=(11, 3.1))
    for ax, (t, a, b) in zip(axes, D): ax.scatter(a, b, s=18, color=[BLUE] * 59 + [ORANGE if t == "one outlier" else BLUE], alpha=.8, lw=0); ax.set_title(f"{t}\n$r$ = {np.corrcoef(a, b)[0, 1]:.2f},  $\\rho$ = {stats.spearmanr(a, b).statistic:.2f}".replace("-", "−"), fontsize=11.5); ax.set_xticks([]); ax.set_yticks([]); ax.set_xlabel("x")
    axes[0].set_ylabel("y"); return fig


@figure
def mutual_information_shapes():
    from sklearn.feature_selection import mutual_info_regression as mi
    r = np.random.default_rng(1); n = 2000; x = r.uniform(-1, 1, n); e = r.normal(0, 1, n); D = {"line": x + .3 * e, "parabola": x**2 + .1 * e, "wave": np.sin(6 * x) + .3 * e, "funnel": x * e}; fig, axes = plt.subplots(1, 4, figsize=(11, 3.1))
    for ax, (t, y) in zip(axes, D.items()): ax.scatter(x[:700], y[:700], s=7, color=BLUE, alpha=.55, lw=0); ax.set_title(f"{t}\n$r$ = {np.corrcoef(x, y)[0, 1]:.2f},  $I$ = {mi(x[:, None], y, random_state=0)[0]:.2f}".replace("-", "−"), fontsize=11.5); ax.set_xticks([]); ax.set_yticks([]); ax.set_xlabel("x")
    axes[0].set_ylabel("y"); return fig


@figure
def schools_income():
    import statsmodels.api as sm
    d = sm.datasets.star98.load_pandas().data; n = d.NABOVE + d.NBELOW; y = 100 * d.NABOVE / n; fig, ax = plt.subplots(figsize=(6.4, 4)); ax.scatter(d.LOWINC, y, s=np.clip(n / 25, 8, 260), color=BLUE, alpha=.5, lw=.6, edgecolor="white"); k = n.idxmax(); ax.annotate("Los Angeles", (d.LOWINC[k], y[k]), xytext=(66, 44), color=INK, fontsize=11, arrowprops=dict(arrowstyle="-", color=MUTED, lw=1)); ax.set_xlabel("pupils from families with low income in %"); ax.set_ylabel("pupils above national median in %"); ax.set_xlim(-2, 96); ax.set_ylim(0, 100); return fig


@figure
def box_cox_family():
    x = np.linspace(.12, 4, 400); fig, ax = plt.subplots(figsize=(6.2, 4))
    for l, c in ((2, "#9aa7b5"), (1, MUTED), (.5, AQUA), (0, BLUE), (-1, ORANGE)): v = np.log(x) if l == 0 else (x**l - 1) / l; ax.plot(x, v, color=c, lw=2.3); k = min(len(x) - 1, np.searchsorted(v, 3.55)); ax.text(x[k] + .06, min(v[k], 3.75) - (.12 if l != 2 else .1), {0: "λ = 0 (log)", 1: "λ = 1", 2: "λ = 2", .5: "λ = 0.5", -1: "λ = −1"}[l], color=INK, fontsize=11, va="center")
    ax.plot(1, 0, "o", color=INK, ms=6); ax.set_xlim(0, 5); ax.set_ylim(-3, 3.8); ax.set_xlabel("x"); ax.set_ylabel("transformed value"); return fig


@figure
def scaling_neighbours():
    from sklearn.datasets import load_wine
    d = load_wine(as_frame=True).data; X = d[["hue", "proline"]].to_numpy(); q = 70; fig, axes = plt.subplots(1, 2, figsize=(9.4, 3.8), sharey=True)
    q = int(np.argmin(((X - [1.0, 900]) / X.std(0))**2 @ [1, 1]))
    for ax, s, t in zip(axes, (1, X.std(0)), ("raw units", "standardized")): D = (((X - X[q]) / s)**2).sum(1); k = np.argsort(D)[1:6]; ax.scatter(*X.T, s=16, color=BLUE, alpha=.45, lw=0); ax.scatter(*X[k].T, s=48, color=ORANGE, lw=0, zorder=4); ax.scatter(*X[q], s=70, color=INK, zorder=5); ax.set_title(t); ax.set_xlabel("hue")
    axes[0].set_ylabel("proline in mg per litre"); return fig


@figure
def bins_lines_splines():
    from sklearn.linear_model import LinearRegression as LR
    from sklearn.pipeline import make_pipeline as mp
    from sklearn.preprocessing import KBinsDiscretizer as KB, SplineTransformer as ST
    T = lambda a: 30 * np.exp(-(a - 18) / 8) + .008 * (a - 45)**2 + 5; r = np.random.default_rng(1); x = r.uniform(18, 85, 300)[:, None]; y = T(x[:, 0]) + r.normal(0, 4, 300); g = np.linspace(18, 85, 1500)[:, None]; fig, axes = plt.subplots(1, 3, figsize=(10.5, 3.4), sharey=True)
    for ax, m, t in zip(axes, (KB(8, encode="onehot-dense", quantile_method="averaged_inverted_cdf"), ST(8, degree=1, knots="quantile"), ST(6, degree=3, knots="quantile")), ("steps", "connected lines", "cubic spline")): ax.scatter(x, y, s=9, color="#9aa7b5", alpha=.6, lw=0); ax.plot(g, mp(m, LR()).fit(x, y).predict(g), color=ORANGE, lw=2.4); ax.plot(g, T(g), color=INK, lw=1.3, ls=(0, (4, 3))); ax.set_title(t); ax.set_xlabel("age")
    axes[0].set_ylabel("risk"); return fig


@figure
def ratio_boundary():
    from sklearn.ensemble import HistGradientBoostingClassifier as H
    r = np.random.default_rng(0); n = 3000; i = r.lognormal(10, .6, n); d = i * r.lognormal(0, .5, n); y = r.random(n) < 1 / (1 + np.exp(-6 * np.log(d / i))); u, v = np.linspace(8.6, 11.4, 300), np.linspace(8.6, 11.4, 300); U, V = np.exp(np.meshgrid(u, v)); fig, axes = plt.subplots(1, 2, figsize=(9.6, 3.9), sharey=True)
    from matplotlib.colors import LinearSegmentedColormap as L
    cm = L.from_list("b", ["#f4f8fd", BLUE]); N = 1000
    for ax, f, t in zip(axes, (lambda a, b: np.c_[a, b], lambda a, b: np.c_[a, b, b / a]), ("income and debt", "with debt / income")): m = H(random_state=0).fit(f(i[:N], d[:N]), y[:N]); P = m.predict_proba(f(U.ravel(), V.ravel()))[:, 1].reshape(U.shape); q = ax.pcolormesh(U / 1000, V / 1000, P, cmap=cm, vmin=0, vmax=1, rasterized=True); ax.plot(np.exp(u) / 1000, np.exp(u) / 1000, color=INK, lw=1.6, ls=(0, (4, 3))); ax.set_xscale("log"); ax.set_yscale("log"); ax.set_ylim(5.5, 89); ax.set_xlim(5.5, 89); ax.set_xticks([10, 30, 80], [10, 30, 80]); ax.set_yticks([10, 30, 80], [10, 30, 80]); ax.minorticks_off(); ax.grid(False); ax.set_title(t); ax.set_xlabel("income in thousands")
    axes[0].set_ylabel("debt in thousands"); return fig


@figure
def encoding_comparison():
    V = {"linear model,\ncode as number": 0, "linear model,\none-hot": 0, "trees,\ncode as number": 0, "trees,\none-hot": 0, "trees,\nnative categories": 0}
    import re
    t = open(OUT.parents[3] / "courses/data-wrangling-eda/22-categorical-encoding.mdx").read(); r = [float(v) for v in re.findall(r"^(?:ridge|trees), .*R2 +([\d.]+)$", t, re.M)]; fig, ax = plt.subplots(figsize=(7, 3.1)); k = list(V)[::-1]; ax.barh(k, r[::-1], color=BLUE, height=.6)
    for i, v in enumerate(r[::-1]): ax.text(v + .008, i, f"{v:.2f}", va="center", color=INK, fontsize=11)
    ax.set_xlim(0, .7); ax.grid(axis="y", visible=False); ax.set_xlabel("cross-validated $R^2$"); return fig


@figure
def target_shrinkage():
    r = np.random.default_rng(0); K = 300; L = r.normal(0, .5, K); z = np.maximum(1, r.pareto(1, K) * 5).astype(int).clip(max=500); c = np.repeat(np.arange(K), z); y = L[c] + r.normal(0, 1.5, len(c)); n = np.bincount(c, minlength=K); m = np.bincount(c, y, minlength=K) / n; s = (n * m + 9 * y.mean()) / (n + 9); fig, axes = plt.subplots(1, 2, figsize=(9.4, 3.5), sharey=True); j = np.random.default_rng(1).uniform(.94, 1.06, K)
    for ax, v, co, t in zip(axes, (m, s), (ORANGE, BLUE), ("raw averages", "after shrinkage with $a$ = 9")): ax.scatter(n * j, v, s=15, color=co, alpha=.65, lw=0); ax.axhline(y.mean(), color=MUTED, lw=1.3, ls=(0, (4, 3))); ax.set_xscale("log"); ax.set_xticks([1, 10, 100, 500], [1, 10, 100, 500]); ax.minorticks_off(); ax.set_title(t); ax.set_xlabel("cases in the category")
    axes[0].set_ylabel("encoded value"); return fig


@figure
def hour_circle():
    fig, (a, b) = plt.subplots(1, 2, figsize=(9.6, 3.7), gridspec_kw={"width_ratios": [1.5, 1]}); h = np.arange(24); c = [ORANGE if k in (23, 1) else BLUE for k in h]; a.plot([0, 23], [0, 0], color=MUTED, lw=1.3, zorder=1); a.scatter(h, 0 * h, s=70, color=c, zorder=3)
    for k in (1, 6, 12, 18, 23): a.text(k, .16, str(k), ha="center", color=INK, fontsize=12)
    a.annotate("", (23, -.28), (1, -.28), arrowprops=dict(arrowstyle="<->", color=INK, lw=1.3)); a.text(12, -.5, "distance 22", ha="center", color=INK, fontsize=12); a.set_ylim(-1, 1); a.axis("off"); w = 2 * np.pi * h / 24; x, y = np.sin(w), np.cos(w); t = np.linspace(0, 2 * np.pi, 200); b.plot(np.sin(t), np.cos(t), color=MUTED, lw=1.3, zorder=1); b.scatter(x, y, s=70, color=c, zorder=3)
    for k in (1, 6, 12, 18, 23): b.text(1.2 * np.sin(2 * np.pi * k / 24), 1.2 * np.cos(2 * np.pi * k / 24), str(k), ha="center", va="center", color=INK, fontsize=12)
    b.plot([x[23], x[1]], [y[23], y[1]], color=ORANGE, lw=2); b.text(0, .72, "distance 0.52", ha="center", color=INK, fontsize=12); b.set_aspect("equal"); b.set_xlim(-1.35, 1.35); b.set_ylim(-1.35, 1.35); b.axis("off"); return fig


@figure
def fourier_profile():
    r = np.random.default_rng(0); H = np.arange(24 * 140) % 24; G = np.linspace(0, 24, 400); p = lambda h: 10 + 4 * np.exp(-((h - 8) / 2)**2) + 6 * np.exp(-((h - 19) / 3)**2) - 5 * np.exp(-((h - 3) / 3)**2); y = p(H) + r.normal(0, 1, len(H)); F = lambda t, K: np.column_stack([np.ones(len(t))] + [f(2 * np.pi * k * t / 24) for k in range(1, K + 1) for f in (np.sin, np.cos)]); m = np.array([y[H == k].mean() for k in range(24)]); fig, axes = plt.subplots(1, 3, figsize=(10.5, 3.2), sharey=True)
    for ax, K in zip(axes, (1, 2, 4)): ax.plot(np.arange(24), m, "o", color=INK, ms=4.5); ax.plot(G, F(G, K) @ np.linalg.lstsq(F(H, K), y, rcond=None)[0], color=BLUE, lw=2.3); ax.set_title(f"{K} wave" + "s" * (K > 1)); ax.set_xticks([0, 6, 12, 18, 24]); ax.set_xlabel("hour of the day")
    axes[0].set_ylabel("demand"); return fig


@figure
def word_weights():
    import inspect, scipy.linalg, scipy.optimize, scipy.signal, scipy.stats
    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.linear_model import LogisticRegression
    T, L = [], []
    for m in (scipy.stats, scipy.signal, scipy.linalg, scipy.optimize):
        for n in sorted(m.__all__):
            f = getattr(m, n)
            if callable(f) and not inspect.isclass(f) and f.__doc__: T.append(" ".join(f.__doc__.split("Parameters")[0].split()).replace(n, " ")); L.append(m.__name__)
    v = TfidfVectorizer(); c = LogisticRegression(max_iter=3000).fit(v.fit_transform(T), L); W = v.get_feature_names_out(); fig, axes = plt.subplots(1, 4, figsize=(11, 2.8), sharex=True)
    for ax, k, w in zip(axes, c.classes_, c.coef_): o = np.argsort(-w)[:5][::-1]; ax.barh(W[o], w[o], color=BLUE, height=.6); ax.set_title(k); ax.grid(axis="y", visible=False); ax.set_xlabel("weight")
    return fig


@figure
def cutoff_timeline():
    r = np.random.default_rng(4); C = 273; fig, ax = plt.subplots(figsize=(8.8, 3.3)); ax.axvspan(C, C + 30, color=ORANGE, alpha=.13, lw=0); ax.axvline(C, color=INK, lw=1.6)
    for k, (rate, end) in enumerate(((.035, 999), (.03, 150), (.012, 999), (.05, 999), (.02, 220))): d = np.cumsum(r.exponential(1 / rate, 40)); d = d[d < min(end, 340)]; ax.plot([0, 345], [k, k], color=GRID, lw=1.2, zorder=1); m = (d >= C) & (d < C + 30); ax.scatter(d[d < C], [k] * (d < C).sum(), s=46, color=BLUE, zorder=3); ax.scatter(d[m], [k] * m.sum(), s=52, color=ORANGE, zorder=3); q = d >= C + 30; ax.scatter(d[q], [k] * q.sum(), s=40, color="#c3c9d0", zorder=3)
    ax.text(C - 4, 4.55, "features", ha="right", color=INK, fontsize=12); ax.text(C + 15, 4.55, "target", ha="center", color=INK, fontsize=12); ax.set_ylim(-.6, 5); ax.set_xlim(0, 345); ax.set_yticks(range(5), [f"customer {k}" for k in "EDCBA"]); ax.grid(False); ax.set_xticks([0, 91, 182, C, 335], ["1 Jan", "1 Apr", "1 Jul", "1 Oct", "1 Dec"]); return fig


@figure
def mode_choice_leak():
    import statsmodels.api as sm
    d = sm.datasets.modechoice.load_pandas().data; fig, axes = plt.subplots(1, 2, figsize=(8.6, 3.1), sharey=True)
    for ax, k, c, t in zip(axes, (1, 0), (ORANGE, BLUE), ("chosen options (n = 210)", "rejected options (n = 630)")): r = (d.invt[d.choice == k] % 5).astype(int).value_counts(normalize=True).reindex(range(5), fill_value=0) * 100; ax.bar(r.index, r, color=c, width=.62); ax.set_title(t); ax.grid(axis="x", visible=False); ax.set_xticks(range(5)); ax.set_xlabel("travel time modulo 5"); [ax.text(i, v + 2, f"{v:.0f}%", ha="center", color=INK, fontsize=11) for i, v in r.items()]
    axes[0].set_ylim(0, 110); axes[0].set_ylabel("share in %"); return fig


@figure
def selection_leak():
    from sklearn.feature_selection import SelectKBest, f_classif
    from sklearn.linear_model import LogisticRegression as L
    from sklearn.model_selection import cross_val_score as cv
    from sklearn.pipeline import make_pipeline as mp
    A, B = [], []
    for s in range(20): r = np.random.default_rng(s); X = r.normal(size=(60, 3000)); y = np.arange(60) % 2; k = SelectKBest(f_classif, k=15); A.append(cv(L(), k.fit_transform(X, y), y, cv=5).mean()); B.append(cv(mp(SelectKBest(f_classif, k=15), L()), X, y, cv=5).mean())
    fig, ax = plt.subplots(figsize=(8, 2.5)); j = np.random.default_rng(0).uniform(-.16, .16, 20); ax.axvline(50, color=MUTED, lw=1.5, ls=(0, (4, 3)))
    for v, y, c in ((A, 1, ORANGE), (B, 0, BLUE)): ax.scatter(100 * np.array(v), y + j, s=42, color=c, alpha=.8, lw=0)
    ax.set_yticks([1, 0], ["selection before\nthe cross-validation", "selection inside\nthe cross-validation"]); ax.set_ylim(-.5, 1.5); ax.set_xlim(20, 102); ax.grid(axis="y", visible=False); ax.set_xlabel("estimated accuracy in %"); return fig


@figure
def validation_uses():
    import re
    t = open(OUT.parents[3] / "courses/data-wrangling-eda/29-validation-schemes.mdx").read(); g = lambda k: float(re.search(r"^  " + re.escape(k) + r" +([\d.]+)$", t, re.M)[1]); N = [("known shops,\nsame period", "known shops, same period", "random rows"), ("known shops,\nnext quarter", "known shops, next quarter", "later weeks"), ("new shops,\nsame period", "new shops, same period", "other shops"), ("new shops,\nnext quarter", "new shops, next quarter", "other shops, later weeks")]; fig, ax = plt.subplots(figsize=(8.4, 3.6)); x = np.arange(4); U = [g(n[1]) for n in N]; E = [g(n[2]) for n in N]; ax.bar(x - .2, U, .37, color=BLUE, label="error in use"); ax.bar(x + .2, E, .37, color="#a9c9f3", label="estimate by the matching division")
    for i in range(4): ax.text(i - .2, U[i] + .04, f"{U[i]:.2f}", ha="center", color=INK, fontsize=11); ax.text(i + .2, E[i] + .04, f"{E[i]:.2f}\n" if 0 else f"{E[i]:.2f}", ha="center", color=INK, fontsize=11)
    ax.axhline(E[0], color=MUTED, lw=1.2, ls=(0, (4, 3)), zorder=0); ax.set_xticks(x, [f"{n[0]}" for n in N]); ax.grid(axis="x", visible=False); ax.set_ylim(0, 3.7); ax.set_ylabel("RMSE"); ax.legend(frameon=False, loc="upper left"); return fig


@figure
def covariate_shift():
    from sklearn.ensemble import HistGradientBoostingRegressor as H
    from sklearn.linear_model import LinearRegression as L
    T = lambda x: np.sin(x) + .3 * x; r = np.random.default_rng(0); x = r.normal(2, 1, 2000); y = T(x) + r.normal(0, .2, 2000); g = np.linspace(-1.5, 8.5, 500); fig, ax = plt.subplots(figsize=(7.6, 3.8)); ax.scatter(x[:600], y[:600], s=8, color="#9aa7b5", alpha=.5, lw=0); ax.plot(g, T(g), color=INK, lw=1.5, ls=(0, (4, 3)))
    for m, c in ((L(), AQUA), (H(random_state=0), BLUE)): ax.plot(g, m.fit(x[:, None], y).predict(g[:, None]), color=c, lw=2.3)
    n = np.random.default_rng(5).normal(6, 1, 60); ax.plot(n, np.full(60, -1.25), "|", color=ORANGE, ms=13, mew=1.6); label(ax, (6, -.93), "new cases", ha="center"); label(ax, (7.4, 3.45), "truth", ha="center"); label(ax, (7.2, .66), "boosted trees", ha="center"); label(ax, (-.6, 1.15), "line", ha="center"); ax.set_ylim(-1.5, 3.9); ax.set_xlim(-1.5, 8.5); ax.set_xlabel("x"); ax.set_ylabel("y"); return fig


@figure
def pipeline_flow():
    from matplotlib.patches import FancyBboxPatch as B
    fig, ax = plt.subplots(figsize=(9.6, 3.6)); ax.axis("off"); ax.set_xlim(0, 10); ax.set_ylim(0, 3.9); X = [2.9, 5.1, 7.3]; N = ["fill gaps", "scale", "model"]; M = ["medians", "means, sds", "weights"]
    for y, c, t, m in ((2.9, BLUE, "training data", ("fit +\ntransform", "fit +\ntransform", "fit")), (.35, ORANGE, "new data", ("transform", "transform", "predict"))):
        ax.text(.95, y + .33, t, ha="center", va="center", color=INK, fontsize=12.5)
        for k, x in enumerate(X): ax.add_patch(B((x - .72, y), 1.44, .66, boxstyle="round,pad=.06", fc="white", ec=c, lw=2)); ax.text(x, y + .33, f"{N[k]}", ha="center", va="center", color=INK, fontsize=12.5)
        for a, b in zip([1.75] + [x + .8 for x in X], [x - .8 for x in X] + [9.0]):
            if b < 9 or y < 1: ax.annotate("", (b, y + .33), (a, y + .33), arrowprops=dict(arrowstyle="-|>", color=c, lw=1.8))
    ax.text(9.05, .68, "predictions", va="center", color=INK, fontsize=12.5)
    for x, m in zip(X, M): ax.annotate("", (x, 2.02), (x, 2.82), arrowprops=dict(arrowstyle="-|>", color=MUTED, lw=1.5)); ax.annotate("", (x, 1.1), (x, 1.62), arrowprops=dict(arrowstyle="-|>", color=MUTED, lw=1.5)); ax.text(x, 1.82, m, ha="center", va="center", color=INK, fontsize=12)
    ax.text(.95, 1.82, "stored values", ha="center", va="center", color=MUTED, fontsize=12); ax.set_xlim(0, 10.3); return fig


@figure
def serving_skew():
    r = np.random.default_rng(0); n = 400; fig, axes = plt.subplots(1, 2, figsize=(8.6, 2.9), sharey=True); e = np.linspace(0, 1, 11)
    for ax, v, c, t in zip(axes, ((np.argsort(np.argsort(r.normal(size=n))) + 1) / n, np.ones(n)), (BLUE, ORANGE), ("whole test table", "one customer at a time")): h = 100 * np.histogram(v, e)[0] / n; ax.bar(e[:-1] + .05, h, .09, color=c); ax.set_title(t); ax.set_xlabel("rank feature"); ax.grid(axis="x", visible=False)
    axes[0].set_ylabel("customers in %"); axes[0].set_ylim(0, 105); return fig


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name in sys.argv[1:] or FIGS:
        fig = FIGS[name](); fig.tight_layout(); fig.savefig(OUT / f"{name}.png", dpi=160, facecolor="white"); plt.close(fig); print(name)
