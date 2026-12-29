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


@figure
def poisson_process():
    r = np.random.default_rng(5); g = r.exponential(.5, 4000); t = np.cumsum(g); u = t[t < 30]; fig, (a, b) = plt.subplots(2, 1, figsize=(7.4, 4.4), height_ratios=[1, 3.2]); a.vlines(u, 0, 1, color=BLUE, lw=1.8); a.axhline(0, color=INK, lw=1); a.set_yticks([]); a.set_xlim(0, 30); a.set_ylim(0, 1.15); a.grid(False); a.set_title(f"{len(u)} arrivals in 30 minutes", fontsize=11); a.spines["left"].set_visible(False); a.set_xlabel("minutes")
    x = np.linspace(0, 3, 300); b.hist(g, bins=np.arange(0, 3.01, .1), density=True, color="#a9c9f3"); b.plot(x, 2 * np.exp(-2 * x), color=ORANGE, lw=2.2); label(b, (.62, 1.1), "density $2e^{-2t}$"); b.set_xlabel("gap between arrivals (minutes)"); b.set_ylabel("density"); b.set_xlim(0, 3); return fig


@figure
def gamma_shapes():
    from scipy import stats
    x = np.linspace(.001, 3, 600); fig, ax = plt.subplots(figsize=(6.8, 3.8))
    for k, c, p in ((1, BLUE, (.1, 1.02)), (3, ORANGE, (.02, .5)), (20, AQUA, (1.22, 1.45))): ax.plot(x, stats.gamma.pdf(x, k, scale=1 / k), color=c, lw=2.2)
    label(ax, (.04, 1.05), "shape 1"); label(ax, (1.75, .42), "shape 3"); label(ax, (1.22, 1.45), "shape 20"); ax.set_xlim(0, 3); ax.set_ylim(0, 1.9); ax.set_xlabel("time, in units of the mean"); ax.set_ylabel("density"); return fig


@figure
def change_of_variables():
    from scipy import stats
    q = stats.norm.ppf(np.linspace(0, 1, 9)[1:-1]) * .7; S = np.r_[-1.75, q, 1.6]; x = np.linspace(-1.9, 1.65, 300); fig, ax = plt.subplots(figsize=(7, 5)); ax.plot(x, np.exp(x), color=INK, lw=1.8)
    f = lambda t: stats.norm.pdf(t, 0, .7); g = lambda y: f(np.log(y)) / y; H = 1.5
    for i in range(8):
        c = "#7fb1ee" if i % 2 else "#cfe1f8"; t = np.linspace(S[i], S[i + 1], 60); y = np.exp(t); ax.fill_between(t, -.25 - H * f(t), -.25, color=c, lw=0); ax.fill_betweenx(y, -2.2 - H * g(y), -2.2, color=c, lw=0)
    for v in q: ax.plot([v, v, -2.2], [-.25, np.exp(v), np.exp(v)], color="#b5bcc5", lw=.8, zorder=1)
    ax.plot(x, -.25 - H * f(x), color=BLUE, lw=1.8); y = np.linspace(.12, 5, 400); ax.plot(-2.2 - H * g(y), y, color=BLUE, lw=1.8)
    label(ax, (.55, 3.3), "$y = e^x$", fontsize=12); label(ax, (.75, -.85), "density of $X$"); label(ax, (-3.5, 2.6), "density of $Y$"); ax.set_xlim(-3.7, 1.7); ax.set_ylim(-1.2, 5); ax.axis("off"); return fig


@figure
def inverse_transform():
    x = np.linspace(0, 4, 300); F = 1 - np.exp(-x); u = (np.arange(20) + .5) / 20; fig, ax = plt.subplots(figsize=(6.6, 4)); ax.plot(x, F, color=INK, lw=1.8); q = -np.log(1 - u)
    for a, b in zip(u, q): ax.plot([0, b, b], [a, a, 0], color="#a9c9f3", lw=1)
    ax.scatter(q, np.zeros(20), color=ORANGE, s=26, zorder=6, clip_on=False); ax.scatter(np.zeros(20), u, color=BLUE, s=26, zorder=6, clip_on=False); label(ax, (2.6, .82), "CDF $F(x)$"); ax.set_xlabel("sample $x = F^{-1}(u)$"); ax.set_ylabel("uniform value $u$"); ax.set_xlim(0, 4); ax.set_ylim(0, 1.03); ax.grid(False); return fig


@figure
def joint_normal():
    from scipy import stats
    g = np.linspace(-3, 3, 200); X, Y = np.meshgrid(g, g); r = .7; Z = np.exp(-(X**2 - 2 * r * X * Y + Y**2) / (2 * (1 - r * r))); fig, (a, b) = plt.subplots(1, 2, figsize=(9.4, 4.2), width_ratios=[1.05, 1])
    a.contour(X, Y, Z, levels=[.05, .2, .4, .6, .8, .95], colors=BLUE, linewidths=1.3); a.set_aspect("equal"); a.set_xlim(-3, 3.9); a.set_ylim(-3, 3.9); f = stats.norm.pdf(g); a.fill_between(g, 3.05, 3.05 + 2 * f, color="#d3e4fa"); a.plot(g, 3.05 + 2 * f, color=BLUE, lw=1); a.fill_betweenx(g, 3.05, 3.05 + 2 * f, color="#d3e4fa"); a.plot(3.05 + 2 * f, g, color=BLUE, lw=1)
    for x0, c in ((-1, AQUA), (1.5, ORANGE)): a.plot([x0, x0], [-3, 3], color=c, lw=2); d = stats.norm(r * x0, np.sqrt(1 - r * r)); b.plot(g, d.pdf(g), color=c, lw=2.2)
    b.plot(g, f, color=MUTED, lw=1.4, ls=(0, (4, 3))); label(b, (-2.9, .47), "given $x = -1$"); label(b, (1.55, .5), "given $x = 1.5$"); label(b, (-2.95, .16), "marginal"); b.set_ylim(0, .62); a.set_xlabel("$x$"); a.set_ylabel("$y$"); b.set_xlabel("$y$"); b.set_ylabel("density"); a.set_xticks(range(-3, 4)); a.set_yticks(range(-3, 4)); return fig


@figure
def same_marginals():
    r = np.random.default_rng(3); n = 700; u = r.random(n); v = r.random(n); fig, axes = plt.subplots(1, 3, figsize=(9.4, 3.3)); w = (u + .12 * r.standard_normal(n)); w = np.argsort(np.argsort(w)) / n; t = np.abs(2 * u - 1)
    for ax, y, n_ in zip(axes, (v, w, t), ("independent", "rising together", "a V-shaped curve")): ax.plot(u, y, "o", ms=2.6, color=BLUE, alpha=.75, mew=0); ax.set_title(n_); ax.set_aspect("equal"); ax.set_xlabel("$x$"); ax.set_xticks([0, .5, 1]); ax.set_yticks([0, .5, 1])
    axes[0].set_ylabel("$y$"); return fig


@figure
def correlation_scatter():
    r = np.random.default_rng(8); fig, axes = plt.subplots(1, 4, figsize=(9.8, 2.9)); 
    for ax, p in zip(axes, (-.9, 0, .5, .95)): x = r.standard_normal(300); y = p * x + np.sqrt(1 - p * p) * r.standard_normal(300); ax.plot(x, y, "o", ms=2.8, color=BLUE, alpha=.8, mew=0); ax.set_title(f"ρ = {p}".replace("-", "−")); ax.set_xlim(-3.3, 3.3); ax.set_ylim(-3.3, 3.3); ax.set_aspect("equal"); ax.set_xticks([-2, 0, 2]); ax.set_yticks([-2, 0, 2])
    return fig


@figure
def anscombe():
    x = [10, 8, 13, 9, 11, 14, 6, 4, 12, 7, 5]; D = [(x, [8.04, 6.95, 7.58, 8.81, 8.33, 9.96, 7.24, 4.26, 10.84, 4.82, 5.68]), (x, [9.14, 8.14, 8.74, 8.77, 9.26, 8.10, 6.13, 3.10, 9.13, 7.26, 4.74]), (x, [7.46, 6.77, 12.74, 7.11, 7.81, 8.84, 6.08, 5.39, 8.15, 6.42, 5.73]), ([8] * 7 + [19] + [8] * 3, [6.58, 5.76, 7.71, 8.84, 8.47, 7.04, 5.25, 12.50, 5.56, 7.91, 6.89])]; fig, axes = plt.subplots(2, 2, figsize=(7.4, 5), sharex=True, sharey=True)
    for ax, (a, b), n in zip(axes.flat, D, "I II III IV".split()): ax.plot([3, 20], [4.5, 13], color=MUTED, lw=1.3); ax.scatter(a, b, s=34, color=ORANGE, zorder=4); ax.text(3.4, 12.2, n, fontsize=12)
    axes[0, 0].set_ylim(2, 14); return fig


@figure
def regression_function():
    r = np.random.default_rng(4); x = r.uniform(0, 10, 700); m = lambda x: 3 + 2.2 * np.sin(x / 2.2) + .25 * x; y = m(x) + r.normal(0, .35 + .09 * x); g = np.linspace(0, 10, 300); fig, ax = plt.subplots(figsize=(7, 3.9)); ax.plot(x, y, "o", ms=3, color="#a9c9f3", mew=0); ax.plot(g, m(g), color=ORANGE, lw=2.6)
    from scipy import stats
    for a in (2, 5, 8): s = .35 + .09 * a; t = np.linspace(-3 * s, 3 * s, 100); ax.fill_betweenx(m(a) + t, a, a + .55 * stats.norm.pdf(t, 0, s), color=BLUE, alpha=.55, lw=0, zorder=4); ax.plot([a, a], [m(a) - 3 * s, m(a) + 3 * s], color=INK, lw=1, zorder=5); ax.scatter(a, m(a), color=INK, s=26, zorder=6)
    label(ax, (2.6, 6.75), "conditional mean"); ax.set_xlabel("$x$"); ax.set_ylabel("$y$"); ax.set_xlim(0, 10); return fig


@figure
def regression_to_mean():
    r = np.random.default_rng(6); x = r.standard_normal(900); y = .6 * x + .8 * r.standard_normal(900); fig, ax = plt.subplots(figsize=(5.4, 4.9)); ax.plot(x, y, "o", ms=3, color="#a9c9f3", mew=0); t = np.array([-3.2, 3.2]); ax.plot(t, t, color=MUTED, lw=1.4, ls=(0, (4, 3))); ax.plot(t, .6 * t, color=ORANGE, lw=2.6)
    ax.annotate("", xy=(2, 1.22), xytext=(2, 1.98), arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.8)); label(ax, (.35, 2.75), "first test +2.0,\nsecond +1.2 on average", va="center", fontsize=10); ax.plot([1.4, 1.95], [2.45, 1.75], color=MUTED, lw=.8); ax.set_aspect("equal"); ax.set_xlim(-3.3, 3.3); ax.set_ylim(-3.3, 3.3); ax.set_xlabel("first test (standard units)"); ax.set_ylabel("second test (standard units)"); return fig


@figure
def cumulant_functions():
    t = np.linspace(-2, .8, 400); fig, ax = plt.subplots(figsize=(6.6, 4)); e = -np.log(1 - t)
    for y, c in ((t + t * t / 2, BLUE), (np.exp(t) - 1, ORANGE), (e, AQUA)): ax.plot(t, y, color=c, lw=2.2)
    ax.plot([-1.2, .9], [-1.2, .9], color=MUTED, lw=1.1, ls=(0, (4, 3))); ax.scatter(0, 0, color=INK, s=30, zorder=6); label(ax, (-1.95, .12), "normal"); label(ax, (-1.95, -.7), "Poisson"); label(ax, (-1.95, -1.3), "exponential"); label(ax, (-.62, -1.12), "slope at 0 = mean = 1", fontsize=10); ax.set_xlabel("$t$"); ax.set_ylabel("$K(t)$"); ax.set_xlim(-2, .85); ax.set_ylim(-1.45, 1.7); return fig


@figure
def running_averages():
    r = np.random.default_rng(10); n = np.arange(1, 5001); fig, ax = plt.subplots(figsize=(7, 3.8)); ax.fill_between(n, .5 - 1 / np.sqrt(n), .5 + 1 / np.sqrt(n), color="#e3eefc", lw=0)
    for k in range(5): ax.plot(n, np.cumsum(r.integers(0, 2, 5000)) / n, color=BLUE, lw=1.1, alpha=.85)
    ax.axhline(.5, color=INK, lw=1.2); ax.set_xscale("log"); ax.set_xlim(5, 5000); ax.set_ylim(.05, .95); ax.set_xticks([10, 100, 1000, 5000], ["10", "100", "1,000", "5,000"]); ax.minorticks_off(); ax.set_xlabel("number of tosses $n$ (log scale)"); ax.set_ylabel("share of heads"); label(ax, (90, .68), "$0.5 \\pm 2\\sigma/\\sqrt{n}$"); return fig


@figure
def cauchy_average():
    r = np.random.default_rng(163); n = np.arange(1, 20001); fig, ax = plt.subplots(figsize=(7, 3.6)); ax.plot(n, np.cumsum(r.standard_cauchy(20000)) / n, color=ORANGE, lw=1.6); ax.plot(n, np.cumsum(r.standard_normal(20000)) / n, color=BLUE, lw=1.6)
    ax.set_xlim(0, 20000); ax.set_xticks(range(0, 20001, 5000), ["0", "5,000", "10,000", "15,000", "20,000"]); ax.set_xlabel("number of draws"); ax.set_ylabel("running average"); label(ax, (12600, -.45), "normal"); return fig


@figure
def clt_exponential():
    from scipy import stats
    z = np.linspace(-3.5, 3.5, 700); fig, axes = plt.subplots(1, 4, figsize=(10, 2.9), sharey=True)
    for ax, n in zip(axes, (1, 2, 5, 30)): f = np.sqrt(n) * stats.gamma.pdf(n + z * np.sqrt(n), n); ax.fill_between(z, f, color="#a9c9f3", lw=0); ax.plot(z, stats.norm.pdf(z), color=ORANGE, lw=2); ax.set_title(f"n = {n}"); ax.set_xticks([-2, 0, 2]); ax.set_xlabel("$z$")
    axes[0].set_ylim(0, 1.02); axes[0].set_ylabel("density"); return fig


@figure
def clt_error():
    from scipy import stats
    z = np.linspace(-6, 6, 60001); N = np.unique(np.geomspace(5, 3000, 40).astype(int)); fig, ax = plt.subplots(figsize=(6.8, 3.9)); P = stats.norm.cdf(z); b = lambda n, p: np.abs(stats.binom.cdf(np.floor(n * p + z * np.sqrt(n * p * (1 - p)) + 1e-9), n, p) - P).max()
    for f, c, t, y in ((lambda n: b(n, .02), ORANGE, "Bernoulli, p = 0.02", .4), (lambda n: b(n, .5), AQUA, "Bernoulli, p = 0.5", .086), (lambda n: np.abs(stats.gamma.cdf(n + z * np.sqrt(n), n) - P).max(), BLUE, "exponential", .0145)): v = [f(n) for n in N]; ax.loglog(N, v, color=c, lw=2.2); label(ax, (130 if y > .3 else (330 if y > .05 else 14), {.4: .26, .086: .036, .0145: .0145}[y]), t, va="center", fontsize=10.5)
    ax.set_xlabel("sample size $n$"); ax.set_ylabel("largest CDF error"); ax.set_xticks([10, 100, 1000], ["10", "100", "1,000"]); ax.set_yticks([.003, .01, .03, .1, .3], ["0.003", "0.01", "0.03", "0.1", "0.3"]); ax.minorticks_off(); ax.set_ylim(.002, .6); return fig


@figure
def sd_and_se():
    from scipy import stats
    x = np.linspace(-3, 23, 600); fig, ax = plt.subplots(figsize=(7, 3.8)); f = stats.norm.pdf(x, 10, 4); g = stats.norm.pdf(x, 10, .8); ax.fill_between(x, f, color=BLUE, alpha=.25, lw=0); ax.plot(x, f, color=BLUE, lw=2); ax.plot(x, g, color=ORANGE, lw=2.2); ax.fill_between(x, g, color=ORANGE, alpha=.15, lw=0)
    for w, y in ((4, .06), (.8, .3)): ax.annotate("", xy=(10 + w, y), xytext=(10, y), arrowprops=dict(arrowstyle="<|-|>", color=INK, lw=1.2, shrinkA=0, shrinkB=0, mutation_scale=9 if w < 1 else 13))
    ax.axvline(10, color=MUTED, lw=.9); label(ax, (14.3, .06), "standard deviation $\\sigma = 4$", va="center"); label(ax, (11.2, .3), "standard error $4/\\sqrt{25} = 0.8$", va="center"); ax.set_xlabel("weight (kg)"); ax.set_ylabel("density"); ax.set_xlim(-3, 23); ax.set_ylim(0, .53); return fig


@figure
def t_densities():
    from scipy import stats
    x = np.linspace(-5, 5, 600); fig, (a, b) = plt.subplots(1, 2, figsize=(9.4, 3.8), width_ratios=[1.4, 1])
    for ax, r in ((a, x), (b, np.linspace(2, 6, 300))):
        for d, c in ((1, AQUA), (4, ORANGE), (30, BLUE)): ax.plot(r, stats.t.pdf(r, d), color=c, lw=2.2)
        ax.plot(r, stats.norm.pdf(r), color=INK, lw=1.4, ls=(0, (4, 3))); ax.set_ylim(0); ax.set_xlabel("$t$")
    a.set_xlim(-5, 5); b.set_xlim(2, 6); a.set_ylabel("density"); label(b, (4.1, .022), "1 df"); label(b, (4.4, .0085), "4 df"); label(b, (2.75, .055), "30 df"); label(b, (2.75, .048), "normal (dashed)"); b.plot([2.08, 2.7], [.0535, .0565], color=MUTED, lw=.8); b.plot([2.14, 2.7], [.041, .0485], color=MUTED, lw=.8); a.set_title("whole curve"); b.set_title("upper tail"); return fig


@figure
def chi_squared_densities():
    from scipy import stats
    x = np.linspace(.03, 40, 1500); fig, ax = plt.subplots(figsize=(7, 3.8))
    for k, c, p in ((1, MUTED, (1.2, .36)), (3, BLUE, (3.1, .2)), (9, ORANGE, (10.2, .1)), (20, AQUA, (22, .063))): ax.plot(x, stats.chi2.pdf(x, k), color=c, lw=2.2); label(ax, p, f"$k = {k}$")
    ax.set_ylim(0, .45); ax.set_xlim(0, 40); ax.set_xlabel("sum of $k$ squared standard normal values"); ax.set_ylabel("density"); return fig


@figure
def anova_groups():
    r = np.random.default_rng(12); e = r.normal(0, 1, (3, 20)); e -= e.mean(1, keepdims=True); jit = r.uniform(-.16, .16, (3, 20)); fig, axes = plt.subplots(1, 2, figsize=(9, 3.7), sharey=True)
    for ax, m, t in zip(axes, ((-.15, .2, -.05), (-1.2, .1, 1.4)), ("equal population means", "different population means")):
        for g in range(3): ax.plot(g + jit[g], e[g] + m[g], "o", ms=5, color=BLUE, alpha=.65, mew=0); ax.plot([g - .3, g + .3], [m[g]] * 2, color=ORANGE, lw=3)
        ax.axhline(np.mean(m), color=MUTED, lw=1, ls=(0, (4, 3))); ax.set_xticks(range(3), ["group A", "group B", "group C"]); ax.set_title(t); ax.set_xlim(-.55, 2.55); ax.grid(axis="x", visible=False)
    axes[0].set_ylabel("result"); return fig


@figure
def likelihood_coin():
    p = np.linspace(.001, .999, 800); fig, ax = plt.subplots(figsize=(6.8, 3.8))
    for n, k, c in ((10, 7, BLUE), (100, 70, ORANGE)): l = k * np.log(p) + (n - k) * np.log(1 - p); ax.plot(p, np.exp(l - l.max()), color=c, lw=2.2)
    ax.axvline(.7, color=MUTED, lw=1, ls=(0, (4, 3))); label(ax, (.27, .42), "7 heads in 10"); label(ax, (.27, .84), "70 heads in 100"); ax.plot([.475, .655], [.85, .66], color=MUTED, lw=.8); ax.set_xlabel("probability of heads $p$"); ax.set_ylabel("likelihood / maximum"); ax.set_xlim(0, 1); ax.set_ylim(0, 1.06); return fig


@figure
def bias_variance_targets():
    r = np.random.default_rng(3); fig, axes = plt.subplots(1, 4, figsize=(9.8, 2.8)); t = np.linspace(0, 2 * np.pi, 200)
    for ax, (b, s, n) in zip(axes, ((0, .28, "low bias, low variance"), (0, .85, "low bias, high variance"), (1.3, .28, "high bias, low variance"), (1.3, .85, "high bias, high variance"))):
        for R in (1, 2, 3): ax.plot(R * np.cos(t), R * np.sin(t), color="#cfd6de", lw=1)
        q = r.normal(0, s, (45, 2)) + b * np.array([.8, .6]); ax.plot(q[:, 0], q[:, 1], "o", ms=4, color=BLUE, alpha=.7, mew=0); ax.plot(0, 0, "+", ms=13, mew=2.2, color=ORANGE); ax.set_xlim(-3.3, 3.7); ax.set_ylim(-3.3, 3.7); ax.set_aspect("equal"); ax.axis("off"); ax.set_title(n, fontsize=10.5)
    return fig


@figure
def interval_coverage():
    from scipy import stats
    r = np.random.default_rng(21); x = r.normal(10, 4, (50, 20)); m = x.mean(1); h = stats.t.ppf(.975, 19) * x.std(1, ddof=1) / np.sqrt(20); miss = np.abs(m - 10) > h; print("misses", miss.sum()); fig, ax = plt.subplots(figsize=(8, 3.6))
    for i in range(50): c = ORANGE if miss[i] else BLUE; ax.plot([i, i], [m[i] - h[i], m[i] + h[i]], color=c, lw=2.4 if miss[i] else 1.6, solid_capstyle="round"); ax.plot(i, m[i], "o", ms=4, color=c)
    ax.axhline(10, color=INK, lw=1.2); ax.set_xticks([0, 9, 19, 29, 39, 49], ["1", "10", "20", "30", "40", "50"]); ax.set_xlim(-1, 50); ax.set_xlabel("sample"); ax.set_ylabel("interval for the mean"); ax.grid(axis="x", visible=False); return fig


@figure
def wald_wilson_coverage():
    from scipy import stats
    n = 30; k = np.arange(n + 1); q = k / n; z = 1.96; h = z * np.sqrt(q * (1 - q) / n); D = 1 + z * z / n; c = (q + z * z / 2 / n) / D; H = z / D * np.sqrt(q * (1 - q) / n + z * z / 4 / n / n); p = np.linspace(.004, .996, 1500); M = stats.binom.pmf(k[:, None], n, p); f = lambda lo, hi: (M * ((lo[:, None] <= p) & (p <= hi[:, None]))).sum(0); fig, ax = plt.subplots(figsize=(7.4, 3.9)); ax.plot(p, f(q - h, q + h), color=ORANGE, lw=1.5); ax.plot(p, f(c - H, c + H), color=BLUE, lw=1.5); ax.axhline(.95, color=INK, lw=1, ls=(0, (4, 3))); ax.set_ylim(.6, 1.01); ax.set_xlim(0, 1); ax.set_xlabel("true proportion $p$"); ax.set_ylabel("coverage"); label(ax, (.1, .74), "Wald"); label(ax, (.42, .985), "Wilson"); label(ax, (.44, .905), "nominal 95% (dashed)", fontsize=10); return fig


@figure
def bootstrap_scheme():
    r = np.random.default_rng(2); fig, ax = plt.subplots(figsize=(9, 3.9)); ax.set_xlim(0, 18); ax.set_ylim(0, 7.6); ax.axis("off"); t = np.linspace(0, 1, 200); from scipy import stats
    ax.fill_between(.3 + 4 * t, 3, 3 + 1.05 * stats.gamma.pdf(t * 9, 2.4), color="#d3e4fa", lw=0); ax.fill_between(.3 + 4 * t, 3, 3 + 6 * stats.gamma.pdf(t * 9, 2.4), color="#d3e4fa", lw=0); ax.plot(.3 + 4 * t, 3 + 6 * stats.gamma.pdf(t * 9, 2.4), color=BLUE, lw=1.8); ax.text(2.3, 2.3, "population $F$\n(unknown)", ha="center", va="top", color=INK)
    v = np.sort(np.round(r.gamma(2.4, 1, 8), 1)); cx = 6.6 + np.arange(8) * .5; ax.scatter(cx, [3.8] * 8, s=95, color=BLUE, zorder=4); ax.text(8.35, 2.3, "sample, gives $\\hat\\theta$", ha="center", va="top", color=INK)
    for y, lab in ((6.2, "$\\hat\\theta^*_1$"), (4.6, "$\\hat\\theta^*_2$"), (1.4, "$\\hat\\theta^*_B$")):
        i = np.sort(r.integers(0, 8, 8)); u, c = np.unique(i, return_counts=True)
        for a, b in zip(u, c):
            for q in range(b): ax.scatter(12.4 + a * .5, y - .25 + q * .33, s=70, color=ORANGE, zorder=4)
        ax.text(17, y, lab, fontsize=14, va="center", color=INK); ax.annotate("", xy=(12, y), xytext=(10.7, 3.8), arrowprops=dict(arrowstyle="-|>", color=MUTED, lw=1.4))
    ax.text(14.2, 3, "⋮", fontsize=18, ha="center", va="center", color=MUTED); ax.annotate("", xy=(6.2, 3.8), xytext=(4.5, 3.8), arrowprops=dict(arrowstyle="-|>", color=MUTED, lw=1.4)); ax.text(5.35, 4.15, "once", ha="center", color=MUTED, fontsize=10); ax.text(10.4, 5.6, "$B$ times", ha="center", color=MUTED, fontsize=10); ax.text(14.2, .35, "resamples with replacement", ha="center", color=INK); return fig


@figure
def permutation_null():
    r = np.random.default_rng(0); h = r.hypergeometric(60, 340, 200, 20000); d = (h - 30) * 2 / 200; u, c = np.unique(np.round(d, 3), return_counts=True); fig, ax = plt.subplots(figsize=(7, 3.7)); ax.bar(u, c / 20000, width=.0078, color=[ORANGE if abs(v) >= .0599 else "#a9c9f3" for v in u]); ax.axvline(.06, color=INK, lw=1.4); ax.text(.063, .098, "observed\n0.06", va="top", color=INK); ax.set_xlabel("difference between the groups"); ax.set_ylabel("share of shuffles"); ax.grid(axis="x", visible=False); ax.set_xlim(-.135, .135); print("tail", (abs(d) >= .0599).mean()); return fig


@figure
def welch_student():
    v = ((.05, .05), (.052, .05), (.29, .05), (.001, .05))
    from scipy import stats
    r = np.random.default_rng(0); D = ((20, 1, 20, 1), (20, 1, 20, 3), (10, 3, 40, 1), (40, 3, 10, 1)); V = []
    for a, s, b, t in D: x, y = r.normal(0, s, (60000, a)), r.normal(0, t, (60000, b)); V.append([(stats.ttest_ind(x, y, axis=1, equal_var=e).pvalue < .05).mean() for e in (True, False)])
    V = np.array(V); fig, ax = plt.subplots(figsize=(8, 3.8)); p = np.arange(4)
    for k, (c, n) in enumerate(((ORANGE, "Student"), (BLUE, "Welch"))):
        ax.bar(p + (k - .5) * .36, V[:, k], width=.34, color=c)
        for i in range(4): ax.text(i + (k - .5) * .36, V[i, k] + .006, f"{V[i, k]:.3f}", ha="center", fontsize=9.5, color=INK)
    ax.text(1.82, .325, "Student", ha="center", color=INK); ax.text(2.18, .088, "Welch", ha="center", color=INK); ax.axhline(.05, color=INK, lw=1, ls=(0, (4, 3)), zorder=5); ax.set_xticks(p, [f"n = {a}, {b}\nsd = {s}, {t}" for a, s, b, t in D]); ax.set_ylabel("false alarm rate"); ax.set_ylim(0, .36); ax.grid(axis="x", visible=False); return fig


@figure
def power_two_curves():
    from scipy import stats
    x = np.linspace(-3.6, 6.4, 900); a = stats.norm.pdf(x); b = stats.norm.pdf(x, 2.8); fig, ax = plt.subplots(figsize=(7.4, 3.8)); m = x >= 1.96; ax.fill_between(x[m], b[m], color=ORANGE, alpha=.3, lw=0); ax.fill_between(x[m], a[m], color=BLUE, alpha=.75, lw=0); q = x <= -1.96; ax.fill_between(x[q], a[q], color=BLUE, alpha=.75, lw=0); ax.plot(x, a, color=BLUE, lw=2.2); ax.plot(x, b, color=ORANGE, lw=2.2); ax.axvline(1.96, color=INK, lw=1.2, ls=(0, (4, 3)))
    ax.text(0, .41, "no effect", ha="center", color=INK); ax.text(2.95, .41, "effect present", ha="center", color=INK); ax.text(3.15, .15, "power 80%", ha="center", color=INK); ax.annotate("2.5%", xy=(2.2, .018), xytext=(5, .07), color=INK, arrowprops=dict(arrowstyle="-", color=MUTED, lw=.8)); ax.text(1.88, .445, "1.96", ha="right", color=INK); ax.set_ylim(0, .47); ax.set_xlim(-3.6, 6.4); ax.set_xlabel("test statistic $Z$"); ax.set_ylabel("density"); return fig


@figure
def power_curves():
    from scipy import stats
    n = np.unique(np.geomspace(5, 1000, 160).astype(int)); fig, ax = plt.subplots(figsize=(7, 3.8))
    for d, c, p in ((.8, AQUA, (13, .74)), (.5, BLUE, (68, .62)), (.2, ORANGE, (215, .36))): c0 = stats.t.ppf(.975, 2 * n - 2); nc = d * np.sqrt(n / 2); ax.plot(n, stats.nct.sf(c0, 2 * n - 2, nc), color=c, lw=2.2); label(ax, p, f"$d = {d}$", ha="left" if d < .8 else "right")
    ax.axhline(.8, color=INK, lw=1, ls=(0, (4, 3))); ax.set_xscale("log"); ax.set_xticks([5, 10, 25, 64, 100, 400, 1000], ["5", "10", "25", "64", "100", "400", "1,000"]); ax.minorticks_off(); ax.set_xlim(5, 1000); ax.set_ylim(0, 1.02); ax.set_xlabel("observations per group (log scale)"); ax.set_ylabel("power"); return fig


@figure
def bh_line():
    from scipy import stats
    r = np.random.default_rng(4); m = 500; s = np.r_[np.full(60, 3.), np.zeros(m - 60)]; p = 2 * stats.norm.sf(abs(r.standard_normal(m) + s)); o = np.argsort(p); q = p[o]; k = np.arange(1, m + 1); K = np.nonzero(q <= .05 * k / m)[0][-1] + 1; T = o >= 60; print("rejected", K, "false", T[:K].sum(), "bonf", (q <= .05 / m).sum()); fig, ax = plt.subplots(figsize=(7.2, 4)); ax.plot([0, 60], [0, .05 * 60 / m], color=INK, lw=1.4); ax.axhline(.05 / m, color=MUTED, lw=1.2, ls=(0, (4, 3))); i = k[:60]; ax.scatter(i[:K], q[:K], s=22, color=ORANGE, zorder=4); ax.scatter(i[K:], q[K:60], s=22, color="#a9c9f3", zorder=4); ax.set_xlim(0, 61); ax.set_ylim(-.0003, .0135); label(ax, (45, .0058 if False else .0036), "$kq/m$ with $q = 0.05$"); label(ax, (38, .0007), "Bonferroni level $0.05/500$", fontsize=10); ax.annotate(f"last point below the line,\nk = {K}", xy=(K, q[K - 1]), xytext=(max(K - 24, 3), .0082), color=INK, arrowprops=dict(arrowstyle="-", color=MUTED, lw=.9)); ax.set_xlabel("rank $k$ of the p-value"); ax.set_ylabel("p-value"); return fig


@figure
def beta_updating():
    from scipy import stats
    t = np.linspace(.001, .999, 700); fig, axes = plt.subplots(1, 2, figsize=(9.6, 3.7))
    for ax, (k, n), n_ in zip(axes, ((3, 3), (45, 60)), ("3 of 3 positive", "45 of 60 positive")):
        L = stats.beta.pdf(t, k + 1, n - k + 1); Q = stats.beta.pdf(t, 8 + k, 2 + n - k); ax.plot(t, stats.beta.pdf(t, 8, 2), color=MUTED, lw=1.6, ls=(0, (4, 3))); ax.plot(t, L, color=ORANGE, lw=1.8); ax.plot(t, Q, color=BLUE, lw=2.4); ax.fill_between(t, Q, color=BLUE, alpha=.14, lw=0); ax.set_title(n_); ax.set_xlabel("share of satisfied guests $\\theta$"); ax.set_xlim(0 if n < 9 else .3, 1); ax.set_ylim(0)
    axes[0].set_ylabel("density"); label(axes[0], (.52, 3.35), "posterior"); label(axes[0], (.07, .55), "likelihood (scaled)"); label(axes[0], (.42, 2.0), "prior"); label(axes[1], (.45, 6), "posterior"); label(axes[1], (.38, 3.9), "likelihood (scaled)"); label(axes[1], (.42, .95), "prior")
    axes[0].plot([.7, .79], [3.4, 3.1], color=MUTED, lw=.8); axes[0].plot([.52, .665], [2, 1.75], color=MUTED, lw=.8); axes[1].plot([.6, .72], [6.1, 5.7], color=MUTED, lw=.8); return fig


@figure
def normal_normal():
    from scipy import stats
    x = np.linspace(13, 28, 600); fig, ax = plt.subplots(figsize=(7, 3.7))
    for m, s, c, w in ((20, 2, MUTED, 2), (24, 1, ORANGE, 2), (23.2, .8**.5, BLUE, 2.6)): ax.plot(x, stats.norm.pdf(x, m, s), color=c, lw=w, ls=(0, (4, 3)) if c == MUTED else "-")
    p = stats.norm.pdf(x, 23.2, .8**.5); ax.fill_between(x, p, color=BLUE, alpha=.14, lw=0); label(ax, (16.6, .215), "forecast (prior)"); label(ax, (25.2, .33), "measurement"); label(ax, (19.7, .42), "posterior"); ax.set_xlabel("temperature (°C)"); ax.set_ylabel("density"); ax.set_xlim(13, 28); ax.set_ylim(0, .48); return fig


@figure
def shrinkage_priors():
    w = np.linspace(-4, 4, 801); b = 1 / np.sqrt(2); fig, (a, c) = plt.subplots(1, 2, figsize=(9.6, 3.9)); a.plot(w, np.exp(-w * w / 2) / np.sqrt(2 * np.pi), color=BLUE, lw=2.2); a.plot(w, np.exp(-abs(w) / b) / 2 / b, color=ORANGE, lw=2.2); label(a, (1.0, .3), "normal"); label(a, (.35, .55), "Laplace"); a.set_xlabel("weight $w$"); a.set_ylabel("prior density"); a.set_title("priors"); a.set_ylim(0, .75)
    c.plot(w, w, color=MUTED, lw=1.4, ls=(0, (4, 3))); c.plot(w, w / 1.7, color=BLUE, lw=2.2); c.plot(w, np.sign(w) * np.maximum(abs(w) - 1.2, 0), color=ORANGE, lw=2.2); label(c, (1.55, 3.3), "no penalty", ha="right"); label(c, (-3.9, -.95), "ridge"); label(c, (1.7, -.55), "lasso"); c.plot([1.75, 1.4], [-.35, .15], color=MUTED, lw=.8); c.plot([1.6, 3.1], [3.4, 3.15], color=MUTED, lw=.8); c.set_xlabel("estimate without penalty $z$"); c.set_ylabel("regularized estimate"); c.set_title("resulting estimates"); c.set_xlim(-4, 4); c.set_ylim(-4, 4); return fig


@figure
def overfitting_fits():
    from numpy.polynomial import Polynomial
    r = np.random.default_rng(5); f = lambda x: np.sin(2 * x) + .3 * x; g = np.linspace(-2.2, 2.2, 300); fig, axes = plt.subplots(1, 3, figsize=(9.8, 3.3), sharey=True); S_ = [(x := r.uniform(-2.3, 2.3, 30), f(x) + r.normal(0, .5, 30)) for _ in range(15)]
    for ax, d, n in zip(axes, (1, 5, 12), ("degree 1", "degree 5", "degree 12")):
        for x, y in S_: ax.plot(g, Polynomial.fit(x, y, d, domain=[-2.3, 2.3])(g), color=BLUE, lw=.9, alpha=.55)
        ax.plot(g, f(g), color=INK, lw=2.2); ax.set_ylim(-3, 3); ax.set_title(n); ax.set_xlabel("$x$")
    axes[0].set_ylabel("$y$"); return fig


@figure
def bias_variance_curve():
    from numpy.polynomial import Polynomial
    f = lambda x: np.sin(2 * x) + .3 * x; g = np.linspace(-2, 2, 101); r = np.random.default_rng(0); D = np.arange(1, 10); B, V = [], []
    for d in D:
        P = np.empty((1000, 101))
        for i in range(1000): x = r.uniform(-2.3, 2.3, 30); P[i] = Polynomial.fit(x, f(x) + r.normal(0, .5, 30), d, domain=[-2.3, 2.3])(g)
        B.append(((P.mean(0) - f(g))**2).mean()); V.append(P.var(0).mean())
    B, V = np.array(B), np.array(V); fig, ax = plt.subplots(figsize=(7, 3.9)); ax.plot(D, B, "o-", color=BLUE, lw=2.2, ms=5); ax.plot(D, V, "o-", color=ORANGE, lw=2.2, ms=5); ax.plot(D, B + V + .25, "o-", color=INK, lw=2.2, ms=5); ax.axhline(.25, color=MUTED, lw=1, ls=(0, (4, 3))); ax.set_ylim(0, 1.0); ax.set_xlim(.8, 9.2); ax.set_xlabel("degree of the polynomial"); ax.set_ylabel("mean squared error"); print(np.round(B, 3), np.round(V, 3)); label(ax, (3.2, .8), "total"); label(ax, (1.2, .52), "bias²"); label(ax, (7.05, .1), "variance"); label(ax, (6.3, .275), "noise", fontsize=10); return fig


@figure
def kfold_diagram():
    fig, ax = plt.subplots(figsize=(8, 3.1)); ax.axis("off"); ax.set_xlim(-1.4, 7.4); ax.set_ylim(-.5, 5.6)
    from matplotlib.patches import Rectangle
    for i in range(5):
        for j in range(5): ax.add_patch(Rectangle((j, 4 - i + .08), .96, .8, color=ORANGE if i == j else "#cfe1f8", lw=0)); (i == j) and ax.text(j + .48, 4 - i + .48, "test", ha="center", va="center", color=INK, fontsize=10.5)
        ax.text(-.15, 4 - i + .48, f"round {i + 1}", ha="right", va="center", color=INK); ax.text(5.2, 4 - i + .48, f"score {i + 1}", va="center", color=INK)
    for j in range(5): ax.text(j + .48, 5.12, f"fold {j + 1}", ha="center", color=MUTED, fontsize=10.5)
    ax.plot([6.35, 6.5, 6.5, 6.35], [.1, .1, 4.9, 4.9], color=MUTED, lw=1.2); ax.text(6.62, 2.5, "average", va="center", color=INK); return fig


@figure
def split_schemes():
    from matplotlib.patches import Rectangle
    r = np.random.default_rng(4); fig, axes = plt.subplots(3, 1, figsize=(8.6, 5.4)); n = 24; T, H, U = "#cfe1f8", ORANGE, "#e9ecef"; perm = r.permutation(n)
    def draw(ax, rows, t):
        ax.axis("off"); ax.set_xlim(-4.6, 24.2); ax.set_ylim(-.9, 4.9); ax.text(-4.6, 4.45, t, color=INK, fontsize=11.5)
        for i, row in enumerate(rows):
            ax.text(-.4, 3 - i + .45, f"round {i + 1}", ha="right", va="center", color=MUTED, fontsize=9.5)
            for j, c in enumerate(row): ax.add_patch(Rectangle((j + .04, 3 - i + .08), .92, .78, color=c, lw=0))
        for q in range(0, 25, 4): ax.plot([q, q], [-.05, 4.05], color=INK, lw=.9)
    draw(axes[0], [[H if j in perm[i::4] else T for j in range(n)] for i in range(4)], "random folds: every group is split")
    G = [(0,), (1,), (2,), (3,)]; gs = [(0, 4), (1, 5), (2,), (3,)]; draw(axes[1], [[H if j // 4 in g else T for j in range(n)] for g in gs], "whole groups held out")
    draw(axes[2], [[T if j < 8 + 4 * i else H if j < 12 + 4 * i else U for j in range(n)] for i in range(4)], "forward validation: training precedes testing"); axes[2].annotate("", xy=(24, -.5), xytext=(0, -.5), arrowprops=dict(arrowstyle="-|>", color=MUTED, lw=1.1)); axes[2].text(12, -.62, "time", ha="center", va="top", color=MUTED, fontsize=10); return fig


@figure
def reliability_diagrams():
    from sklearn.ensemble import RandomForestClassifier
    from sklearn.linear_model import LogisticRegression
    from sklearn.naive_bayes import GaussianNB
    r = np.random.default_rng(0)

    def make(n): z = r.standard_normal((n, 4)); X = np.repeat(z, 5, axis=1) + .5 * r.standard_normal((n, 20)); return X, (r.random(n) < 1 / (1 + np.exp(-z @ [2.2, -1.6, 1.3, .9]))).astype(int)
    (a, c), (b, d) = make(6000), make(6000); fig, axes = plt.subplots(2, 3, figsize=(9.8, 4.9), height_ratios=[3, 1], sharex=True)
    for k, (m, t) in enumerate(((LogisticRegression(max_iter=2000), "logistic regression"), (GaussianNB(), "naive Bayes"), (RandomForestClassifier(100, random_state=0, n_jobs=-1), "random forest"))):
        p = m.fit(a, c).predict_proba(b)[:, 1]; i = np.minimum((p * 10).astype(int), 9); n = np.bincount(i, minlength=10); q = np.bincount(i, p, 10) / n; f = np.bincount(i, d, 10) / n; ax = axes[0, k]; ax.plot([0, 1], [0, 1], color=MUTED, lw=1.2, ls=(0, (4, 3))); ax.plot(q, f, "o-", color=BLUE, lw=2, ms=5); ax.set_title(t); ax.set_ylim(0, 1); ax.set_xlim(0, 1); h = axes[1, k]; h.bar(np.arange(10) / 10 + .05, n, width=.09, color="#a9c9f3"); h.set_ylim(0, 2600); h.grid(axis="x", visible=False); h.set_xlabel("predicted probability"); h.set_xticks([0, .5, 1]); h.set_yticks([0, 1000, 2000], ["0", "1,000", "2,000"] if k == 0 else [])
        if k: ax.set_yticklabels([])
    axes[0, 0].set_ylabel("observed frequency"); axes[1, 0].set_ylabel("cases"); return fig


@figure
def calibration_maps():
    from sklearn.isotonic import IsotonicRegression
    from sklearn.linear_model import LogisticRegression
    from sklearn.naive_bayes import GaussianNB
    r = np.random.default_rng(0)
    def make(n): z = r.standard_normal((n, 4)); X = np.repeat(z, 5, axis=1) + .5 * r.standard_normal((n, 20)); return X, (r.random(n) < 1 / (1 + np.exp(-z @ [2.2, -1.6, 1.3, .9]))).astype(int)
    lg = lambda p: np.log(np.clip(p, 1e-6, 1 - 1e-6) / (1 - np.clip(p, 1e-6, 1 - 1e-6)))
    (A, a), (C, c), (T, t) = make(6000), make(2000), make(20000); m = GaussianNB().fit(A, a); pc, pt = m.predict_proba(C)[:, 1], m.predict_proba(T)[:, 1]; pl = LogisticRegression().fit(lg(pc)[:, None], c); iso = IsotonicRegression(out_of_bounds="clip").fit(pc, c); g = np.linspace(.0005, .9995, 1200); fig, (x, y) = plt.subplots(1, 2, figsize=(9.6, 4.2))
    x.plot([0, 1], [0, 1], color=MUTED, lw=1.2, ls=(0, (4, 3))); x.plot(g, iso.predict(g), color=ORANGE, lw=1.8); x.plot(g, pl.predict_proba(lg(g)[:, None])[:, 1], color=BLUE, lw=2.4); x.set_title("learned functions"); x.set_xlabel("probability announced by naive Bayes"); x.set_ylabel("calibrated probability"); label(x, (.62, .33), "isotonic regression"); label(x, (.12, .62), "Platt scaling"); x.plot([.74, .7], [.38, float(iso.predict([.7])[0]) - .01], color=MUTED, lw=.8); x.plot([.24, .27], [.61, float(pl.predict_proba([[lg(.27)]])[0, 1]) + .01], color=MUTED, lw=.8)
    y.plot([0, 1], [0, 1], color=MUTED, lw=1.2, ls=(0, (4, 3)))
    for p, k in ((pt, MUTED), (pl.predict_proba(lg(pt)[:, None])[:, 1], BLUE)): i = np.minimum((p * 10).astype(int), 9); n = np.bincount(i, minlength=10); y.plot(np.bincount(i, p, 10) / n, np.bincount(i, t, 10) / n, "o-", color=k, lw=2, ms=5)
    y.set_title("reliability on test data"); y.set_xlabel("predicted probability"); y.set_ylabel("observed frequency"); label(y, (.08, .5), "before"); label(y, (.34, .19), "after"); y.plot([.265, .335], [.255, .215], color=MUTED, lw=.8)
    for q in (x, y): q.set_xlim(0, 1); q.set_ylim(0, 1); q.set_aspect("equal")
    return fig


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name in sys.argv[1:] or FIGS:
        fig = FIGS[name](); fig.tight_layout(); fig.savefig(OUT / f"{name}.png", dpi=160, facecolor="white"); plt.close(fig); print(name)
