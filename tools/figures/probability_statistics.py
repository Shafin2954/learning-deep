#!/usr/bin/env python3
"""Draw the explanatory figures of the Probability & Statistics course.

    python tools/figures/probability_statistics.py            # all figures
    python tools/figures/probability_statistics.py sure-event # only these

Files go to web/public/figures/probability-statistics/<name>.png. Names describe the picture, not the
chapter number, so renumbering a course never breaks a link.
"""
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

OUT = Path(__file__).resolve().parents[2] / "web/public/figures/probability-statistics"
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
def two_dice():
    fig, ax = plt.subplots(figsize=(4.8, 4.6)); ax.grid(False)
    for i in range(1, 7):
        for j in range(1, 7):
            h = i + j == 7; ax.add_patch(plt.Rectangle((i - .46, j - .46), .92, .92, color=BLUE if h else "#eef1f5", zorder=2)); ax.text(i, j, f"{i},{j}", ha="center", va="center", color="white" if h else INK, zorder=3, fontsize=11)
    ax.set_xlim(.4, 6.6); ax.set_ylim(.4, 6.6); ax.set_aspect("equal"); ax.set_xlabel("blue die"); ax.set_ylabel("orange die"); ax.tick_params(length=0); return fig


@figure
def birthday_curve():
    n = np.arange(1, 71); p = 1 - np.cumprod((365 - n + 1) / 365); fig, ax = plt.subplots(figsize=(6.6, 3.7)); ax.plot(n, p, color=BLUE, lw=2.2); ax.plot([0, 23, 23], [p[22], p[22], 0], color=MUTED, lw=1.2, ls=(0, (4, 3))); ax.scatter(23, p[22], s=60, color=ORANGE, zorder=5)
    label(ax, (25, .47), "23 people: 0.507"); label(ax, (43, .85), "50 people: 0.970", va="top"); ax.scatter(50, p[49], s=60, color=ORANGE, zorder=5); ax.set_xlim(0, 70); ax.set_ylim(0, 1.02); ax.set_xlabel("people in the group"); ax.set_ylabel("P(shared birthday)"); return fig


@figure
def condition_die():
    fig, axes = plt.subplots(2, 1, figsize=(6.6, 3.2))
    for ax, given in zip(axes, (False, True)):
        ax.axis("off"); ax.set_xlim(-2.3, 6.6); ax.set_ylim(-.55, .75)
        ax.text(-2.3, 0, "given > 3:\nP(even) = 2/3" if given else "no information:\nP(even) = 3/6", va="center", color=INK, fontsize=11)
        for k in range(1, 7):
            out = given and k <= 3; c = "white" if out else (BLUE if k % 2 == 0 else "#dfe4ea")
            ax.add_patch(plt.Rectangle((k - .42, -.42), .84, .84, facecolor=c, edgecolor="#cfd5dc", lw=1.2, ls=":" if out else "-")); ax.text(k, 0.05, str(k), ha="center", va="center", fontsize=15, color="#b8bec6" if out else ("white" if k % 2 == 0 else INK)); ax.text(k, -.3, "" if out else ("1/3" if given else "1/6"), ha="center", va="center", fontsize=9, color="white" if k % 2 == 0 else MUTED)
    return fig


@figure
def simpson():
    R = {"A": (81 / 87, 273 / 350, 192 / 263), "B": (234 / 270, 289 / 350, 55 / 80)}; fig, ax = plt.subplots(figsize=(6.8, 3.9))
    for t, c, d in (("A", BLUE, -.17), ("B", ORANGE, .17)):
        for i, (v, n) in enumerate(zip((R[t][0], R[t][2], R[t][1]), ((87, 270), (263, 80), (350, 350)))):
            ax.bar(i + d, v * 100, .32, color=c); ax.text(i + d, v * 100 + 1, f"{v:.0%}", ha="center", color=INK); ax.text(i + d, 4, f"{t}\nn={n[t == 'B']}", ha="center", color="white", fontsize=9)
    ax.set_xticks(range(3), ["small stones", "large stones", "all patients"]); ax.set_ylim(0, 105); ax.set_ylabel("success rate (%)"); ax.grid(axis="x", visible=False); return fig


@figure
def base_rate():
    fig, ax = plt.subplots(figsize=(7.4, 3.9)); ax.axis("off"); C = ["#191919"] * 0
    # 1000 squares of ten people: 10 ill, 50 false alarms (49.5), 940 healthy negatives
    for k in range(1000):
        c, r = divmod(k, 20); col = ORANGE if k < 10 else (BLUE if k < 60 else "#e3e8ee"); ax.add_patch(plt.Rectangle((c, 19 - r), .86, .86, color=col))
    ax.set_xlim(-.5, 50.5); ax.set_ylim(-4.2, 20.5); ax.set_aspect("equal")
    for x, col, t in ((0, ORANGE, "ill, 100 people\n(99 test positive)"), (16, BLUE, "healthy but positive,\n495 people"), (34, "#cdd5de", "healthy and negative,\n9,405 people")):
        ax.add_patch(plt.Rectangle((x, -2.6), 1.2, 1.2, color=col)); ax.text(x + 1.8, -2.0, t, va="center", fontsize=10)
    return fig


@figure
def posterior_prevalence():
    p = np.linspace(1e-4, 1, 600); f = lambda p: .99 * p / (.99 * p + .05 * (1 - p)); fig, ax = plt.subplots(figsize=(6.4, 3.9)); ax.plot(p, f(p), color=BLUE, lw=2.2); ax.plot([0, 1], [0, 1], color=MUTED, lw=1.2, ls=(0, (4, 3)))
    for q, dx, dy in ((.01, .03, -.02), (.1, .04, -.03), (.5, .02, -.08)): ax.scatter(q, f(q), s=55, color=ORANGE, zorder=5); label(ax, (q + dx, f(q) + dy), f"prior {q:.0%} → {f(q):.0%}", va="top" if q == .5 else "center")
    ax.set_xlabel("prior probability (prevalence)"); ax.set_ylabel("P(disease | positive)"); ax.set_xlim(-.01, 1); ax.set_ylim(0, 1.03); return fig


@figure
def pmf_cdf():
    x = np.arange(2, 13); p = (6 - np.abs(x - 7)) / 36; F = np.cumsum(p); fig, (a, b) = plt.subplots(1, 2, figsize=(9.2, 3.5)); a.bar(x, p, .7, color=BLUE); a.set_title("PMF $p(x)$"); a.set_xticks(x); a.grid(axis="x", visible=False); a.set_xlabel("total $x$"); b.set_xlabel("total $x$")
    e = np.r_[x, 13.5]; b.hlines(np.r_[0, F], np.r_[1, x], e, color=BLUE, lw=2.4); b.vlines(x, np.r_[0, F[:-1]], F, color="#a9c9f3", lw=1.2, ls=":"); b.scatter(x, F, color=BLUE, s=24, zorder=5); b.set_title("CDF $F(x)$"); b.set_xticks(x); b.set_xlim(1, 13.5); return fig


@figure
def pdf_cdf():
    x = np.linspace(0, 5, 400); s = (x >= .5) & (x <= 1.5); fig, (a, b) = plt.subplots(1, 2, figsize=(9.2, 3.5)); a.plot(x, np.exp(-x), color=BLUE, lw=2.2); a.fill_between(x[s], np.exp(-x[s]), color="#a9c9f3"); a.set_title("density $f(x)$"); label(a, (1.75, .42), "area = 0.383"); a.set_ylim(0, 1.05); a.set_xlim(0, 5)
    F = lambda t: 1 - np.exp(-t); b.plot(x, F(x), color=BLUE, lw=2.2); b.plot([0, .5, .5], [F(.5), F(.5), 0], color=MUTED, lw=1, ls=":"); b.plot([0, 1.5, 1.5], [F(1.5), F(1.5), 0], color=MUTED, lw=1, ls=":"); b.annotate("", xy=(.18, F(1.5)), xytext=(.18, F(.5)), arrowprops=dict(arrowstyle="<->", color=ORANGE, lw=2)); label(b, (2.0, .5), "rise = 0.383"); b.plot([.3, 1.95], [.56, .52], color=MUTED, lw=.8); b.set_title("CDF $F(x)$"); b.set_xlim(0, 5); b.set_ylim(0, 1.05); a.set_xlabel("$x$"); b.set_xlabel("$x$"); return fig


@figure
def balance_point():
    x, p = np.array([2, 3, 4, 12]), np.array([.3, .3, .3, .1]); m = (x * p).sum(); fig, ax = plt.subplots(figsize=(6.8, 3.1)); ax.bar(x, p, .7, color=BLUE); ax.axhline(0, color=INK, lw=2.5); ax.scatter(m, -.035, marker="^", s=260, color=ORANGE, zorder=5, clip_on=False); label(ax, (m + .5, -.042), "mean 3.9", va="center")
    ax.scatter(3, -.035, marker="^", s=120, facecolor="white", edgecolor=MUTED, zorder=5, clip_on=False); ax.text(2.5, -.042, "3 without\nthe value 12", ha="right", va="center", color=MUTED, fontsize=9.5)
    for a, b in zip(x, p): ax.text(a, b + .008, f"{b}", ha="center")
    ax.set_ylim(-.09, .35); ax.set_xlim(-.6, 13); ax.set_xticks(range(0, 14, 2)); ax.set_yticks([0, .1, .2, .3]); ax.set_xlabel("value"); ax.set_ylabel("probability"); ax.grid(axis="x", visible=False); return fig


@figure
def skewed_mean_median():
    from scipy import stats
    d = stats.lognorm(.8); x = np.linspace(.001, 7, 500); fig, ax = plt.subplots(figsize=(6.6, 3.5)); ax.plot(x, d.pdf(x), color=BLUE, lw=2.2); s = x <= 1; ax.fill_between(x[s], d.pdf(x[s]), color="#d3e4fa")
    for v, c, t, h in ((1, INK, "median 1.00", .72), (d.mean(), ORANGE, f"mean {d.mean():.2f}", .55)): ax.plot([v, v], [0, h], color=c, lw=1.8); label(ax, (v + .08, h), t, va="center")
    ax.set_xlim(0, 7); ax.set_ylim(0, .8); ax.set_xlabel("$x$"); ax.set_ylabel("density"); return fig


@figure
def binomial_shapes():
    from scipy import stats
    k = np.arange(21); fig, axes = plt.subplots(1, 3, figsize=(9.4, 3.1), sharey=True)
    for ax, p in zip(axes, (.05, .3, .5)): ax.bar(k, stats.binom.pmf(k, 20, p), .8, color=BLUE); ax.scatter(20 * p, -.012, marker="^", color=ORANGE, s=70, clip_on=False, zorder=5); ax.set_title(f"p = {p}, sd = {np.sqrt(20 * p * (1 - p)):.2f}"); ax.set_xlabel("successes"); ax.grid(axis="x", visible=False); ax.set_ylim(0, .4); ax.set_xticks([0, 5, 10, 15, 20]); ax.tick_params(axis="x", pad=8)
    axes[0].set_ylabel("probability"); return fig


@figure
def poisson_limit():
    from scipy import stats
    k = np.arange(11); fig, axes = plt.subplots(1, 3, figsize=(9.4, 3.1), sharey=True)
    for ax, n in zip(axes, (6, 15, 100)): ax.bar(k, stats.binom.pmf(k, n, 3 / n), .8, color="#a9c9f3"); ax.plot(k, stats.poisson.pmf(k, 3), "o", color=ORANGE, ms=5.5); ax.set_title(f"n = {n}, p = {3 / n:.2f}"); ax.set_xlabel("count"); ax.grid(axis="x", visible=False); ax.set_xticks(range(0, 11, 2))
    axes[0].set_ylabel("probability"); return fig


@figure
def overdispersion():
    from scipy import stats
    k = np.arange(21); fig, ax = plt.subplots(figsize=(6.8, 3.7)); a, b = stats.poisson.pmf(k, 4), stats.nbinom.pmf(k, 2, 2 / 6)
    ax.bar(k - .2, a, .38, color=BLUE, label="Poisson, variance 4"); ax.bar(k + .2, b, .38, color=ORANGE, label="varying rates, variance 12"); ax.legend(frameon=False); ax.set_xlabel("count"); ax.set_ylabel("probability"); ax.set_xticks(range(0, 21, 2)); ax.grid(axis="x", visible=False); return fig


@figure
def normal_areas():
    from scipy import stats
    x = np.linspace(-4, 4, 800); y = stats.norm.pdf(x); fig, ax = plt.subplots(figsize=(7.2, 4))
    for k, c in ((3, "#e3eefc"), (2, "#b5d1f6"), (1, "#7fb1ee")): s = np.abs(x) <= k; ax.fill_between(x[s], y[s], color=c, lw=0)
    ax.plot(x, y, color=BLUE, lw=2.2)
    for k, h, p in ((1, -.028, "68.3%"), (2, -.062, "95.4%"), (3, -.096, "99.7%")): ax.annotate("", xy=(k, h), xytext=(-k, h), arrowprops=dict(arrowstyle="<->", color=INK, lw=1.2)); label(ax, (0, h), p, ha="center", va="center", fontsize=10.5)
    ax.set_ylim(-.12, .43); ax.set_yticks([0, .1, .2, .3, .4]); ax.set_xticks(range(-4, 5)); ax.set_xlabel("standard deviations from the mean"); ax.set_ylabel("density"); return fig


@figure
def qq_plots():
    from scipy import stats
    r = np.random.default_rng(12); S = (("normal", r.normal(0, 1, 300)), ("skewed", r.exponential(1, 300)), ("heavy tails", r.standard_t(2.5, 300))); q = stats.norm.ppf((np.arange(1, 301) - .5) / 300); fig, axes = plt.subplots(1, 3, figsize=(9.4, 3.3))
    for ax, (n, s) in zip(axes, S): s = np.sort(s); m = (np.percentile(s, 75) - np.percentile(s, 25)) / 1.349; ax.plot([-3, 3], np.median(s) + m * np.array([-3, 3]), color=MUTED, lw=1.2); ax.plot(q, s, "o", color=BLUE, ms=3.2); ax.set_title(n); ax.set_xlabel("normal quantile")
    axes[0].set_ylabel("sample value"); return fig


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name in sys.argv[1:] or FIGS:
        fig = FIGS[name](); fig.tight_layout(); fig.savefig(OUT / f"{name}.png", dpi=160, facecolor="white"); plt.close(fig); print(name)
