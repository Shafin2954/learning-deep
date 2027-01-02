#!/usr/bin/env python3
"""Draw the explanatory figures of the Classical ML course.

    python tools/figures/classical_ml.py            # all figures
    python tools/figures/classical_ml.py split-and-score # only these

Files go to web/public/figures/classical-ml/<name>.png. Names describe the picture, not the
chapter number, so renumbering a course never breaks a link.
"""
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "web/public/figures/classical-ml"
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


@figure
def split_and_score():
    from matplotlib.patches import FancyBboxPatch as B
    fig, ax = plt.subplots(figsize=(8.8, 2.9)); ax.axis("off"); ax.set_xlim(-.1, 14.4); ax.set_ylim(-.1, 4.4)
    def b(x, y, w, h, t, c): ax.add_patch(B((x, y), w, h, boxstyle="round,pad=0,rounding_size=.12", fc=c, ec="#9aa7b5")); ax.text(x + w / 2, y + h / 2, t, ha="center", va="center", fontsize=11.5)
    b(0, .3, 2.2, 3.7, "all\nexamples", "#eef1f4"); b(3.9, 1.7, 3, 2.3, "training data\n70%", "#dbe9fb"); b(3.9, .3, 3, 1.1, "test data 30%", "#fde5d8"); b(8.5, 2.2, 2.2, 1.3, "model", "#d9f3ec"); b(12, .3, 2.3, 1.1, "test error", "#fde5d8")
    for p, q in (((2.3, 2.15), (3.8, 2.85)), ((2.3, 2.15), (3.8, .85)), ((7, 2.85), (8.4, 2.85)), ((7, .85), (11.9, .85)), ((9.6, 2.1), (9.6, 1))): ax.annotate("", q, p, arrowprops=dict(arrowstyle="-|>", color=MUTED, lw=1.8))
    ax.text(7.7, 3.1, "fit", ha="center", color=MUTED); ax.text(9.75, 1.5, "predict", color=MUTED); return fig


@figure
def regression_losses():
    e = np.linspace(-3, 3, 400); fig, ax = plt.subplots(figsize=(6.8, 3.3)); ax.plot(e, e**2, color=BLUE, lw=2.3); ax.plot(e, np.abs(e), color=ORANGE, lw=2.3); ax.plot(e, np.where(np.abs(e) < 1, e**2 / 2, np.abs(e) - .5), color=AQUA, lw=2.3); ax.set_ylim(0, 6); ax.set_xlim(-3, 3.9); ax.set_xlabel("error $y - \\hat y$"); ax.set_ylabel("loss"); ax.text(2.42, 5.5, " squared"); ax.text(3.05, 3.05, "absolute"); ax.text(3.05, 2.35, "Huber"); return fig


def _poly(deg, n=15, seed=3):
    r = np.random.default_rng(seed); x = np.sort(r.uniform(0, 1, n)); y = np.sin(2 * np.pi * x) + r.normal(0, .2, n); return x, y, np.polynomial.Polynomial.fit(x, y, deg)


@figure
def three_degrees():
    fig, axes = plt.subplots(1, 3, figsize=(9.2, 3), sharey=True); g = np.linspace(0, 1, 800)
    for ax, d, t in zip(axes, (1, 4, 14), ("too rigid", "suitable", "too flexible")): x, y, p = _poly(d); gg = g[(g >= x[0]) & (g <= x[-1])]; ax.plot(g, np.sin(2 * np.pi * g), color=MUTED, ls=(0, (4, 3)), lw=1.4); ax.plot(gg, p(gg), color=BLUE, lw=2.2); ax.plot(x, y, "o", color=INK, ms=5); ax.set_ylim(-2, 2); ax.set_title(f"degree {d}: {t}"); ax.set_xlabel("x")
    axes[0].set_ylabel("y"); return fig


@figure
def learning_curves():
    r = np.random.default_rng(0); xn = r.uniform(0, 1, 2000); f = lambda x: np.sin(2 * np.pi * x); yn = f(xn) + r.normal(0, .2, 2000); N = [10, 12, 15, 20, 30, 45, 70, 110, 180, 300]; fig, axes = plt.subplots(1, 2, figsize=(8.6, 3.3), sharey=True)
    for ax, d in zip(axes, (1, 7)):
        T, V = [], []
        for n in N:
            o = []
            for _ in range(300): x = r.uniform(0, 1, n); y = f(x) + r.normal(0, .2, n); p = np.polynomial.Polynomial.fit(x, y, d, domain=[0, 1]); o.append((np.mean((y - p(x))**2), np.mean((yn - p(xn))**2)))
            a = np.median(o, 0); T.append(a[0]); V.append(a[1])
        ax.plot(N, V, color=ORANGE, lw=2.3); ax.plot(N, T, color=BLUE, lw=2.3); ax.axhline(.04, color=MUTED, ls=":", lw=1.5); ax.set_xscale("log"); ax.set_xticks([10, 30, 100, 300], [10, 30, 100, 300]); ax.minorticks_off(); ax.set_ylim(0, .5); ax.set_title(f"degree {d}"); ax.set_xlabel("number of examples")
    axes[0].set_ylabel("mean squared error"); axes[0].text(60, .27, "new data"); axes[0].text(60, .155, "training data"); axes[1].text(25, .15, "new data"); return fig


@figure
def least_squares_line():
    from sklearn.datasets import load_diabetes
    d = load_diabetes(as_frame=True, scaled=False); x, y = d.data["bmi"].to_numpy(), d.target.to_numpy(); b, a = np.polyfit(x, y, 1); fig, ax = plt.subplots(figsize=(7.4, 3.7)); ax.plot(x, y, "o", color="#a9c9f3", ms=4.5); i = np.random.default_rng(5).choice(442, 16, replace=False); ax.vlines(x[i], y[i], a + b * x[i], color=ORANGE, lw=1.6); ax.plot(x[i], y[i], "o", color=BLUE, ms=5); g = np.array([18, 42.2]); ax.plot(g, a + b * g, color=INK, lw=2); ax.set_xlabel("body mass index"); ax.set_ylabel("progression after one year"); return fig


@figure
def residual_patterns():
    r = np.random.default_rng(0); x = r.uniform(0, 10, 300); C = {"no pattern": 2 + 3 * x + r.normal(0, 3, 300), "a curve is missing": 2 + .35 * x**2 + r.normal(0, 3, 300), "growing spread": 2 + 3 * x + r.normal(0, .3 + .9 * x)}; fig, axes = plt.subplots(1, 3, figsize=(9.2, 2.9)); A = np.c_[np.ones(300), x]
    for ax, (t, y) in zip(axes, C.items()): p = A @ np.linalg.lstsq(A, y)[0]; ax.plot(p, y - p, "o", color=BLUE, ms=3, alpha=.6); ax.axhline(0, color=INK, lw=1.2); m = np.abs(y - p).max() * 1.1; ax.set_ylim(-m, m); ax.set_title(t); ax.set_xlabel("prediction")
    axes[0].set_ylabel("residual"); return fig


@figure
def ridge_path():
    from sklearn.datasets import load_diabetes
    from sklearn.linear_model import Ridge
    d = load_diabetes(as_frame=True, scaled=False); X = d.data; Z = ((X - X.mean()) / X.std()).to_numpy(); a = np.logspace(-2, 5, 120); W = np.array([Ridge(alpha=v).fit(Z, d.target).coef_ for v in a]); fig, ax = plt.subplots(figsize=(7.8, 3.8)); hi = {"bmi": BLUE, "s1": ORANGE, "s2": AQUA}
    for j, n in enumerate(X.columns): ax.plot(a, W[:, j], color=hi.get(n, "#c9ced4"), lw=2.4 if n in hi else 1.5, zorder=3 if n in hi else 2)
    ax.set_xscale("log"); ax.axhline(0, color=INK, lw=1); ax.set_xlabel("penalty $\\alpha$"); ax.set_ylabel("weight")
    label(ax, (.012, 28.5), "bmi"); label(ax, (.012, -33.5), "s1"); label(ax, (.012, 16), "s2"); label(ax, (.012, 39), "s5", color=MUTED); return fig


@figure
def shrinkage_rules():
    b = np.linspace(-3, 3, 601); fig, ax = plt.subplots(figsize=(6.4, 3.6)); ax.plot(b, b, color=MUTED, ls=(0, (4, 3)), lw=1.3); ax.plot(b, b / 2, color=ORANGE, lw=2.4); ax.plot(b, np.sign(b) * np.maximum(np.abs(b) - 1, 0), color=BLUE, lw=2.4); ax.axhline(0, color="#bdbdbd", lw=1, zorder=1); ax.axvline(0, color="#bdbdbd", lw=1, zorder=1)
    ax.set_xlim(-3, 3.9); ax.set_xlabel("weight of least squares $b$"); ax.set_ylabel("penalized weight $w$"); ax.text(3.05, 2.9, "no penalty", va="center"); ax.text(3.05, 2.06, "lasso", va="center"); ax.text(3.05, 1.45, "ridge", va="center"); return fig


@figure
def corner_and_disc():
    from matplotlib.patches import Polygon, Circle
    b = np.array([.5, 2.3]); H = np.array([[1.6, .2], [.2, 1.0]]); g = np.linspace(-1.6, 3, 400); X, Y = np.meshgrid(g, g); Q = H[0, 0] * (X - b[0])**2 + 2 * H[0, 1] * (X - b[0]) * (Y - b[1]) + H[1, 1] * (Y - b[1])**2; t = np.linspace(0, 2 * np.pi, 20001); q = lambda P: H[0, 0] * (P[0] - b[0])**2 + 2 * H[0, 1] * (P[0] - b[0]) * (P[1] - b[1]) + H[1, 1] * (P[1] - b[1])**2
    fig, axes = plt.subplots(1, 2, figsize=(8.6, 4.1))
    for ax, n in zip(axes, ("lasso", "ridge")):
        c = np.array([np.cos(t), np.sin(t)]); c = c / np.abs(c).sum(0) if n == "lasso" else c; i = q(c).argmin(); w = c[:, i]; lv = q(w)
        ax.add_patch(Polygon(c.T, closed=True, fc="#dbe9fb", ec=BLUE, lw=2)); ax.contour(X, Y, Q, levels=[lv * .25, lv, lv * 2.0], colors=[ORANGE], linewidths=[1.2, 2.2, 1.2]); ax.plot(*b, "o", color=INK, ms=6); ax.plot(*w, "o", color=BLUE, ms=9, zorder=5); plane(ax, (-1.5, 2.9), (-1.4, 3)); ax.set_xticks([-1, 0, 1, 2]); ax.set_yticks([-1, 0, 1, 2]); ax.set_xlabel("$w_1$"); ax.set_ylabel("$w_2$"); ax.set_title(n); label(ax, (b[0] + .12, b[1] + .05), "least squares", fontsize=10)
    return fig


@figure
def logistic_curve():
    import statsmodels.api as sm
    from sklearn.linear_model import LogisticRegression
    d = sm.datasets.spector.load_pandas().data; m = LogisticRegression(alpha=0).fit(d[["GPA", "PSI"]].to_numpy(), d["GRADE"]); g = np.linspace(2, 4.05, 200); fig, ax = plt.subplots(figsize=(7.4, 3.7)); r = np.random.default_rng(0)
    for k, c in ((0, BLUE), (1, ORANGE)): s = d[d.PSI == k]; ax.plot(g, m.predict_proba(np.c_[g, np.full(200, k)])[:, 1], color=c, lw=2.4); ax.plot(s.GPA, s.GRADE + r.uniform(-.03, .03, len(s)), "o", color=c, ms=6, alpha=.75)
    ax.set_xlabel("previous average (GPA)"); ax.set_ylabel("probability of a better grade"); ax.text(2.62, .47, "new method"); ax.text(3.62, .3, "usual teaching"); return fig


@figure
def roc_and_precision():
    from sklearn.datasets import make_classification
    from sklearn.linear_model import LogisticRegression
    from sklearn.metrics import roc_curve, precision_recall_curve
    from sklearn.model_selection import train_test_split
    X, y = make_classification(40_000, n_features=12, n_informative=6, weights=[.975], class_sep=1.1, flip_y=.01, random_state=4); a, b, c, d = train_test_split(X, y, test_size=.5, stratify=y, random_state=0); p = LogisticRegression().fit(a, c).predict_proba(b)[:, 1]
    fig, axes = plt.subplots(1, 2, figsize=(8.8, 3.9)); f, t, _ = roc_curve(d, p); q, r, _ = precision_recall_curve(d, p); axes[0].plot(f, t, color=BLUE, lw=2.3); axes[0].plot([0, 1], [0, 1], color=MUTED, ls=(0, (4, 3)), lw=1.3); axes[1].plot(r[:-1], q[:-1], color=BLUE, lw=2.3); axes[1].axhline(d.mean(), color=MUTED, ls=(0, (4, 3)), lw=1.3)
    for s, dx, dy in ((.5, .04, -.03), (.2, .04, -.03), (.05, .04, -.03)): k = p >= s; tp = (k & (d == 1)).sum() / d.sum(); fp = (k & (d == 0)).sum() / (d == 0).sum(); pr = d[k].mean(); axes[0].plot(fp, tp, "o", color=ORANGE, ms=7, zorder=5); axes[1].plot(tp, pr, "o", color=ORANGE, ms=7, zorder=5); axes[0].text(fp + dx, tp + dy, str(s)); axes[1].text(tp + .03, pr + .02, str(s))
    axes[0].set_xlabel("false positive rate"); axes[0].set_ylabel("recall"); axes[0].set_title("ROC curve"); axes[0].text(.56, .46, "guessing", color=MUTED); axes[1].set_xlabel("recall"); axes[1].set_ylabel("precision"); axes[1].set_ylim(0, 1.02); axes[1].set_title("precision-recall curve"); axes[1].text(.02, d.mean() + .025, "guessing", color=MUTED); return fig


@figure
def digit_weights():
    from matplotlib.colors import LinearSegmentedColormap as C
    from sklearn.datasets import load_digits
    from sklearn.linear_model import LogisticRegression
    X, y = load_digits(return_X_y=True); m = LogisticRegression(max_iter=2000).fit(X / 16, y); cm = C.from_list("d", [ORANGE, "#f5f5f5", BLUE]); v = np.abs(m.coef_[[0, 1, 3, 7]]).max(); fig, axes = plt.subplots(1, 4, figsize=(8.4, 2.5))
    for ax, k in zip(axes, (0, 1, 3, 7)): ax.imshow(m.coef_[k].reshape(8, 8), cmap=cm, vmin=-v, vmax=v); ax.set_title(f"class {k}"); ax.axis("off")
    return fig


@figure
def poisson_model():
    from scipy import stats
    fig, ax = plt.subplots(figsize=(7.4, 3.9)); x = np.linspace(0, 3.4, 200); mu = lambda t: np.exp(.3 + .75 * t); ax.plot(x, mu(x), color=ORANGE, lw=2.4)
    for t in (.4, 1.2, 2.0, 2.8):
        k = np.arange(0, 25); p = stats.poisson(mu(t)).pmf(k); k, p = k[p > .002], p[p > .002]; ax.barh(k, p * 1.1, left=t, height=.7, color="#a9c9f3", edgecolor=BLUE, lw=.8, zorder=3); ax.plot([t, t], [0, k.max() + .5], color=MUTED, lw=1)
    ax.set_xlabel("feature $x$"); ax.set_ylabel("count"); ax.set_ylim(-.6, 23); ax.set_xlim(-.1, 3.9); ax.text(3.15, 9, "expected\ncount $\\mu$"); return fig


@figure
def variance_functions():
    fig, ax = plt.subplots(figsize=(6.6, 3.5)); m = np.linspace(0, 2, 200); ax.plot(m, np.ones(200) * .6, color=MUTED, lw=2.3); ax.plot(m, m, color=BLUE, lw=2.3); ax.plot(m, m**2, color=ORANGE, lw=2.3); k = m[m <= 1]; ax.plot(k, k * (1 - k), color=AQUA, lw=2.3); ax.set_xlim(0, 2.75); ax.set_ylim(0, 3); ax.set_xlabel("expected value $\\mu$"); ax.set_ylabel("variance"); ax.text(2.04, .6, "normal: constant", va="center"); ax.text(2.04, 2, "Poisson: $\\mu$", va="center"); ax.text(1.1, 2.6, "gamma: $\\phi\\mu^2$"); ax.text(1.04, .08, "Bernoulli: $\\mu(1-\\mu)$"); return fig


@figure
def b_splines():
    from sklearn.preprocessing import SplineTransformer
    r = np.random.default_rng(2); x = np.sort(r.uniform(0, 10, 80)); y = np.sin(x) + .25 * x + r.normal(0, .3, 80); T = SplineTransformer(n_knots=7).fit(np.array([[0.], [10.]])); w = np.linalg.lstsq(T.transform(x[:, None]), y)[0]; g = np.linspace(0, 10, 500); B = T.transform(g[:, None]); fig, ax = plt.subplots(2, 1, figsize=(7.6, 4.8), sharex=True, height_ratios=[1, 1.9])
    for k in range(B.shape[1]): b = np.where(B[:, k] > 0, B[:, k], np.nan); ax[0].plot(g, b, color=BLUE if k != 6 else ORANGE, lw=1.6 if k != 6 else 2.6)
    ax[0].set_ylabel("$B_k(x)$"); ax[1].plot(x, y, "o", color="#a9c9f3", ms=4.5); ax[1].plot(g, B @ w, color=BLUE, lw=2.4); ax[1].plot(g, np.where(B[:, 6] > 0, B[:, 6] * w[6], np.nan), color=ORANGE, lw=2.4); i = B[:, 6].argmax(); ax[1].text(g[i], B[i, 6] * w[6] * .45, ha="center", s= "one term $w_kB_k(x)$"); ax[1].set_xlabel("x"); ax[1].set_ylabel("y"); return fig


@figure
def additive_curves():
    import pandas as pd
    from sklearn.compose import make_column_transformer
    from sklearn.linear_model import RidgeCV
    from sklearn.pipeline import make_pipeline
    from sklearn.preprocessing import SplineTransformer
    r = np.random.default_rng(0); n = 2000; d = pd.DataFrame({"h": r.uniform(0, 24, n), "t": r.normal(15, 8, n), "o": r.integers(0, 2, n)}); F = {"h": lambda h: 12 * np.sin((h - 8) * np.pi / 12), "t": lambda t: .06 * (t - 18)**2}; y = 50 + F["h"](d.h) + F["t"](d.t) - 6 * d.o + r.normal(0, 4, n); m = make_pipeline(make_column_transformer((SplineTransformer(n_knots=10), ["h", "t"]), remainder="passthrough"), RidgeCV(alphas=np.logspace(-4, 3, 15))).fit(d, y)
    fig, axes = plt.subplots(1, 2, figsize=(8.8, 3.4), sharey=True)
    for ax, c, g, l in zip(axes, "ht", (np.linspace(.2, 23.8, 200), np.linspace(-3, 33, 200)), ("hour of the day", "temperature (°C)")): e = pd.DataFrame({"h": np.full(200, 12.), "t": np.full(200, 15.), "o": 0}); e[c] = g; f = m.predict(e); ax.plot(g, f - f.mean(), color=BLUE, lw=2.4); t = F[c](g); ax.plot(g, t - t.mean(), color=INK, lw=1.4, ls=(0, (4, 3))); ax.set_xlabel(l)
    axes[0].set_ylabel("contribution to the demand"); axes[0].set_xticks(range(0, 25, 6)); return fig


@figure
def neighbour_regions():
    from matplotlib.colors import ListedColormap
    from sklearn.datasets import make_moons
    from sklearn.neighbors import KNeighborsClassifier
    X, y = make_moons(400, noise=.35, random_state=0); a, b = np.meshgrid(np.linspace(-2, 3, 260), np.linspace(-1.7, 2.2, 220)); fig, axes = plt.subplots(1, 3, figsize=(9.2, 3.1), sharey=True)
    for ax, k in zip(axes, (1, 15, 150)): z = KNeighborsClassifier(k).fit(X, y).predict(np.c_[a.ravel(), b.ravel()]).reshape(a.shape); ax.pcolormesh(a, b, z, cmap=ListedColormap(["#dbe9fb", "#fde3d5"]), shading="nearest", rasterized=True); ax.contour(a, b, z, levels=[.5], colors=[INK], linewidths=1); ax.scatter(*X.T, c=[BLUE if v == 0 else ORANGE for v in y], s=8, zorder=3); ax.set_title(f"k = {k}"); ax.grid(False); ax.set_xticks([]); ax.set_yticks([])
    return fig


@figure
def neighbourhood_size():
    s = np.linspace(0, .3, 400); fig, ax = plt.subplots(figsize=(6.8, 3.7))
    for p, c in ((1, "#9dc1f0"), (2, "#62a0e8"), (3, BLUE), (10, "#174f8d"), (100, INK)): ax.plot(s, s**(1 / p), color=c, lw=2.3); ax.text(.303, .3**(1 / p), f"p = {p}", va="center" if p < 100 else "bottom", fontsize=11)
    ax.set_xlim(0, .345); ax.set_ylim(0, 1.08); ax.set_xlabel("share of the data in the neighbourhood"); ax.set_ylabel("edge length"); return fig


@figure
def densities_to_posterior():
    from scipy import stats
    from sklearn.datasets import load_wine
    d = load_wine(as_frame=True); x = d.data["flavanoids"].to_numpy(); y = d.target.to_numpy(); g = np.linspace(0, 4.6, 500); D = np.array([np.mean(y == c) * stats.norm(x[y == c].mean(), x[y == c].std()).pdf(g) for c in range(3)]); fig, ax = plt.subplots(2, 1, figsize=(7.4, 4.9), sharex=True)
    for c, k in enumerate((BLUE, ORANGE, AQUA)): ax[0].plot(g, D[c], color=k, lw=2.3); ax[0].plot(x[y == c], np.full((y == c).sum(), -.02 - .025 * c), "|", color=k, ms=6); ax[1].plot(g, D[c] / D.sum(0), color=k, lw=2.3)
    ax[0].text(3.45, .27, "grower 1"); ax[0].text(1.95, .285, "grower 2", ha="center"); ax[0].text(1.12, .33, "grower 3"); ax[0].set_ylabel("density × frequency"); ax[1].set_ylabel("probability of the class"); ax[1].set_xlabel("flavonoids"); return fig


@figure
def word_weights():
    from sklearn.feature_extraction.text import CountVectorizer
    from sklearn.naive_bayes import MultinomialNB
    T = ["win a free prize now", "free click win win", "meeting notes attached", "free lunch at the meeting", "claim your prize click now", "notes for the project meeting"]; v = CountVectorizer(); N = v.fit_transform(T); L = MultinomialNB().fit(N, [1, 1, 0, 0, 1, 0]).feature_log_prob_; w = L[1] - L[0]; o = np.argsort(w, kind="stable"); n = v.get_feature_names_out()[o]; w = w[o]
    fig, ax = plt.subplots(figsize=(6.8, 4.6)); ax.barh(range(len(w)), w, color=[ORANGE if x > 0 else BLUE for x in w], height=.68); ax.set_yticks(range(len(w)), n); ax.axvline(0, color=INK, lw=1); ax.grid(axis="y", visible=False); ax.tick_params(axis="y", length=0, colors=INK); ax.set_xlabel("weight $\\ln\\theta_{spam} - \\ln\\theta_{normal}$"); ax.text(.9, 2, "speaks for spam", ha="center"); ax.text(-1, 12, "speaks for normal mail", ha="center"); return fig


def _ellipse(ax, mu, C, color, k=(1, 2), **kw):
    t = np.linspace(0, 2 * np.pi, 200); L = np.linalg.cholesky(C)
    for s in k: e = np.asarray(mu)[:, None] + s * L @ np.array([np.cos(t), np.sin(t)]); ax.plot(*e, color=color, lw=1.6, **kw)


@figure
def lda_ellipses():
    from sklearn.datasets import load_iris
    from sklearn.discriminant_analysis import LinearDiscriminantAnalysis as M
    d = load_iris(); X, y = d.data[:, 2:], d.target; m = M(store_covariance=True).fit(X, y); a, b = np.meshgrid(np.linspace(.5, 7.3, 500), np.linspace(-.3, 2.9, 400)); z = m.predict(np.c_[a.ravel(), b.ravel()]).reshape(a.shape); fig, ax = plt.subplots(figsize=(7.4, 4.1)); ax.contour(a, b, z, levels=[.5, 1.5], colors=[INK], linewidths=1.4)
    for c, k in enumerate((BLUE, ORANGE, AQUA)): ax.plot(*X[y == c].T, "o", color=k, ms=4.5, alpha=.6); _ellipse(ax, m.means_[c], m.covariance_, k)
    ax.text(1.5, .95, "setosa", ha="center"); ax.text(3.6, 1.85, "versicolor", ha="center"); ax.text(4.9, 2.5, "virginica", ha="center"); ax.set_xlabel("petal length (cm)"); ax.set_ylabel("petal width (cm)"); ax.set_xlim(.5, 7.3); ax.set_ylim(-.3, 2.9); return fig


@figure
def lda_and_qda():
    from matplotlib.colors import ListedColormap
    from sklearn.discriminant_analysis import LinearDiscriminantAnalysis as L, QuadraticDiscriminantAnalysis as Q
    r = np.random.default_rng(0); t = r.integers(0, 2, 400); X = r.normal(size=(400, 2)) * np.where(t == 1, 3., 1.)[:, None] + np.outer(t, [.5, 0]); a, b = np.meshgrid(np.linspace(-11, 11, 300), np.linspace(-10, 10, 260)); fig, axes = plt.subplots(1, 2, figsize=(8.6, 3.8), sharey=True)
    for ax, m, n in zip(axes, (L(), Q()), ("LDA", "QDA")): z = m.fit(X, t).predict(np.c_[a.ravel(), b.ravel()]).reshape(a.shape); ax.pcolormesh(a, b, z, cmap=ListedColormap(["#dbe9fb", "#fde3d5"]), shading="nearest", rasterized=True); ax.contour(a, b, z, levels=[.5], colors=[INK], linewidths=1.4); ax.scatter(*X.T, c=[BLUE if v == 0 else ORANGE for v in t], s=10); ax.set_xlim(-11, 11); ax.set_ylim(-10, 10); ax.set_title(n); ax.grid(False); ax.set_xticks([]); ax.set_yticks([])
    return fig


@figure
def fisher_direction():
    r = np.random.default_rng(1); C = np.linalg.cholesky(np.array([[1, .9], [.9, 1]])); X = np.vstack([r.normal(size=(300, 2)) @ C.T, r.normal(size=(300, 2)) @ C.T + [1.6, .4]]); y = np.repeat([0, 1], 300); m = [X[y == c].mean(0) for c in (0, 1)]; S = sum(np.cov(X[y == c].T) for c in (0, 1)); fig, axes = plt.subplots(2, 2, figsize=(8.6, 5.6), height_ratios=[2, 1])
    for j, (w, n) in enumerate(((m[1] - m[0], "line between the means"), (np.linalg.solve(S, m[1] - m[0]), "Fisher's direction"))):
        w = w / np.linalg.norm(w); ax = axes[0, j]; ax.scatter(*X.T, c=[BLUE if v == 0 else ORANGE for v in y], s=8, alpha=.6); c = X.mean(0); ax.plot([c[0] - 3 * w[0], c[0] + 3 * w[0]], [c[1] - 3 * w[1], c[1] + 3 * w[1]], color=INK, lw=2); ax.plot(*np.array(m).T, "o", color=INK, ms=6); ax.set_aspect("equal"); ax.set_xlim(-3.6, 5.2); ax.set_ylim(-3.2, 3.6); ax.set_title(n); z = X @ w; b = np.linspace(z.min(), z.max(), 34)
        for v, k in ((0, BLUE), (1, ORANGE)): axes[1, j].hist(z[y == v], bins=b, color=k, alpha=.6)
        axes[1, j].set_xlabel("position along the line"); axes[1, j].set_yticks([])
    return fig


@figure
def wine_projection():
    from sklearn.datasets import load_wine
    from sklearn.discriminant_analysis import LinearDiscriminantAnalysis as L
    X, y = load_wine(return_X_y=True); Z = L(n_components=2).fit_transform((X - X.mean(0)) / X.std(0), y); fig, ax = plt.subplots(figsize=(6.8, 4))
    for c, k in enumerate((BLUE, ORANGE, AQUA)): ax.plot(*Z[y == c].T, "o", color=k, ms=5.5, alpha=.75)
    for c, (dx, dy) in enumerate(((0, 3.1), (0, -3.2), (0, 2.8))): q = Z[y == c].mean(0); label(ax, (q[0] + dx, q[1] + dy), f"grower {c + 1}", ha="center")
    ax.set_xlabel("first direction"); ax.set_ylabel("second direction"); return fig


@figure
def widest_street():
    from sklearn.svm import SVC
    r = np.random.default_rng(3); X = np.vstack([r.normal([0, 0], .7, (25, 2)), r.normal([3, 2.5], .7, (25, 2))]); y = np.repeat([-1, 1], 25); m = SVC(kernel="linear", C=1e6).fit(X, y); w, b = m.coef_[0], m.intercept_[0]; fig, ax = plt.subplots(figsize=(6.4, 4.7)); g = np.array([-2.5, 5.5])
    for s, l in ((-1, (0, (5, 3))), (0, "-"), (1, (0, (5, 3)))): ax.plot(g, (s - b - w[0] * g) / w[1], color=INK, lw=1.3 if s else 2.2, ls=l)
    ax.fill_between(g, (-1 - b - w[0] * g) / w[1], (1 - b - w[0] * g) / w[1], color="#eef1f4", zorder=0); ax.scatter(*X.T, c=[BLUE if v < 0 else ORANGE for v in y], s=28, zorder=3); ax.scatter(*X[m.support_].T, s=150, fc="none", ec=INK, lw=1.5, zorder=4); ax.set_xlim(-2, 5); ax.set_ylim(-2, 4.6); ax.set_aspect("equal"); ax.set_xlabel("$x_1$"); ax.set_ylabel("$x_2$"); return fig


@figure
def hinge_loss():
    z = np.linspace(-2.5, 3, 400); fig, ax = plt.subplots(figsize=(6.8, 3.4)); ax.plot(z, (z < 0) * 1., color="#9aa7b5", lw=1.8); ax.plot(z, np.maximum(0, 1 - z), color=BLUE, lw=2.4); ax.plot(z, np.log1p(np.exp(-z)), color=ORANGE, lw=2.4); ax.set_ylim(-.05, 3.6); ax.set_xlabel("$y\\,f(x)$"); ax.set_ylabel("loss"); ax.text(-1.55, 2.85, "hinge loss"); ax.text(1.2, .42, "log loss"); ax.text(-2.4, .72, "error yes or no", color=MUTED); return fig


@figure
def lifted_circles():
    from sklearn.datasets import make_circles
    X, y = make_circles(300, noise=.08, factor=.4, random_state=0); z = (X**2).sum(1); fig = plt.figure(figsize=(8.8, 4)); a = fig.add_subplot(1, 2, 1); c = [BLUE if v else ORANGE for v in y]; a.scatter(*X.T, c=c, s=14); a.set_aspect("equal"); a.set_xlabel("$x_1$"); a.set_ylabel("$x_2$"); b = fig.add_subplot(1, 2, 2, projection="3d"); g = np.linspace(-1.2, 1.2, 2); G, H = np.meshgrid(g, g); b.plot_surface(G, H, np.full((2, 2), .5), color="#9aa7b5", alpha=.35, zorder=1); b.scatter(X[:, 0], X[:, 1], z, c=c, s=12); b.view_init(14, -60); b.set_xlabel("$x_1$"); b.set_ylabel("$x_2$"); b.set_zlabel("$x_1^2+x_2^2$"); b.set_xticks([-1, 0, 1]); b.set_yticks([-1, 0, 1]); b.set_zticks([0, .5, 1]); return fig


@figure
def gamma_regions():
    from matplotlib.colors import ListedColormap
    from sklearn.datasets import make_moons
    from sklearn.svm import SVC
    X, y = make_moons(300, noise=.25, random_state=0); a, b = np.meshgrid(np.linspace(-1.9, 2.9, 260), np.linspace(-1.4, 1.9, 200)); fig, axes = plt.subplots(1, 3, figsize=(9.2, 2.8))
    for ax, k in zip(axes, (.1, 2, 100)): z = SVC(gamma=k).fit(X, y).predict(np.c_[a.ravel(), b.ravel()]).reshape(a.shape); ax.pcolormesh(a, b, z, cmap=ListedColormap(["#dbe9fb", "#fde3d5"]), shading="nearest", rasterized=True); ax.contour(a, b, z, levels=[.5], colors=[INK], linewidths=1); ax.scatter(*X.T, c=[BLUE if v == 0 else ORANGE for v in y], s=8); ax.set_title(f"$\\gamma$ = {k}"); ax.grid(False); ax.set_xticks([]); ax.set_yticks([]); ax.set_xlim(-1.9, 2.9); ax.set_ylim(-1.4, 1.9)
    return fig


@figure
def split_search():
    from sklearn.datasets import load_diabetes
    d = load_diabetes(as_frame=True, scaled=False); x, y = d.data["s5"].to_numpy(), d.target.to_numpy(); o = np.argsort(x); x, y = x[o], y[o]; n = len(y); k = np.arange(1, n); l = np.cumsum(y)[:-1]; e = ((y**2).sum() - l**2 / k - (y.sum() - l)**2 / (n - k)) / n; ok = x[1:] > x[:-1]; t = ((x[1:] + x[:-1]) / 2)[ok]; e = e[ok]; s = t[e.argmin()]
    fig, ax = plt.subplots(2, 1, figsize=(7.4, 5), sharex=True, height_ratios=[1.6, 1]); ax[0].plot(x, y, "o", color="#a9c9f3", ms=4)
    for a, b, q in ((x.min(), s, y[x <= s].mean()), (s, x.max(), y[x > s].mean())): ax[0].plot([a, b], [q, q], color=ORANGE, lw=3)
    for q in ax: q.axvline(s, color=INK, lw=1.3, ls=(0, (4, 3)))
    ax[1].plot(t, e, color=BLUE, lw=2); ax[0].set_ylabel("progression"); ax[1].set_ylabel("mean squared error"); ax[1].set_xlabel("blood value s5"); ax[1].text(s + .03, 5600, f"best threshold {s:.2f}"); return fig


@figure
def tree_boxes():
    from matplotlib.patches import Rectangle
    from sklearn.datasets import load_diabetes
    from sklearn.tree import DecisionTreeRegressor
    d = load_diabetes(as_frame=True, scaled=False); X, y = d.data[["bmi", "s5"]].to_numpy(), d.target.to_numpy(); t = DecisionTreeRegressor(max_leaf_nodes=6).fit(X, y).tree_; cm = plt.get_cmap("Blues"); fig, ax = plt.subplots(figsize=(7, 4.2)); L, U = X.min(0) - [.8, .1], X.max(0) + [.8, .1]
    def go(i, l, u):
        if t.children_left[i] < 0: v = t.value[i, 0, 0]; ax.add_patch(Rectangle(l, *(u - l), fc=cm((v - 60) / 330), ec=INK, lw=1.2, zorder=1)); label(ax, (l + u) / 2, f"{v:.0f}", ha="center", va="center"); return
        j, c = t.feature[i], t.threshold[i]; a, b = u.copy(), l.copy(); a[j] = c; b[j] = c; go(t.children_left[i], l, a); go(t.children_right[i], b, u)
    go(0, L, U); ax.plot(*X.T, "o", color=ORANGE, ms=2.6, alpha=.7, zorder=3); ax.set_xlim(L[0], U[0]); ax.set_ylim(L[1], U[1]); ax.grid(False); ax.set_xlabel("body mass index"); ax.set_ylabel("blood value s5"); return fig


@figure
def pruning_curve():
    from sklearn.datasets import load_diabetes
    from sklearn.model_selection import KFold
    from sklearn.tree import DecisionTreeRegressor as T
    X, y = load_diabetes(return_X_y=True, scaled=False); N = [2, 3, 4, 6, 8, 12, 20, 35, 60, 100, 180, 300]; tr = [np.mean((y - T(max_leaf_nodes=n, random_state=0).fit(X, y).predict(X))**2) for n in N]; cv = []
    path = T(random_state=0).cost_complexity_pruning_path(X, y).ccp_alphas; rows = {}
    for a in np.r_[path[np.unique(np.geomspace(14, len(path), 12).astype(int) * -1)], path[-14:]]:
        m = T(random_state=0, ccp_alpha=a).fit(X, y); e = [np.mean((y[v] - T(random_state=0, ccp_alpha=a).fit(X[u], y[u]).predict(X[v]))**2) for u, v in KFold(10, shuffle=True, random_state=0).split(X)]; rows[m.get_n_leaves()] = (np.mean((y - m.predict(X))**2), np.mean(e))
    n = sorted(rows); fig, ax = plt.subplots(figsize=(7.2, 3.6)); ax.plot(n, [rows[k][1] for k in n], color=ORANGE, lw=2.3); ax.plot(n, [rows[k][0] for k in n], color=BLUE, lw=2.3); ax.set_xscale("log"); ax.set_xticks([1, 3, 10, 30, 100, 300], [1, 3, 10, 30, 100, 300]); ax.minorticks_off(); ax.set_ylim(0, 7000); ax.set_xlabel("number of leaves"); ax.set_ylabel("mean squared error"); ax.text(19, 6000, "cross-validation", ha="center"); ax.text(13, 1500, "training data", ha="center"); return fig


def _dia():
    from sklearn.datasets import load_diabetes
    from sklearn.ensemble import RandomForestRegressor as F
    from sklearn.model_selection import train_test_split
    X, y = load_diabetes(return_X_y=True, as_frame=True, scaled=False); X["random"] = np.random.default_rng(0).normal(size=442); A, B, a, b = train_test_split(X, y, test_size=.4, random_state=0); return A, B, a, b, F(300, max_features=.5, random_state=0, n_jobs=2).fit(A, a)


@figure
def bagged_trees():
    from sklearn.tree import DecisionTreeRegressor as T
    f = lambda x: np.sin(6 * x) + .5 * x; r = np.random.default_rng(0); x = r.uniform(0, 1, 200)[:, None]; y = f(x[:, 0]) + r.normal(0, .4, 200); g = np.linspace(.01, .99, 500)[:, None]; P = []
    for _ in range(200): k = r.integers(0, 200, 200); P.append(T().fit(x[k], y[k]).predict(g))
    fig, axes = plt.subplots(1, 2, figsize=(9, 3.5), sharey=True)
    for p, c in zip(P, (BLUE, ORANGE, AQUA)): axes[0].plot(g, p, color=c, lw=1)
    axes[1].plot(x, y, "o", color="#a9c9f3", ms=3.5); axes[1].plot(g, np.mean(P, 0), color=BLUE, lw=2.2)
    for ax, t in zip(axes, ("three trees", "average of 200 trees")): ax.plot(g, f(g[:, 0]), color=INK, ls=(0, (4, 3)), lw=1.6); ax.set_title(t); ax.set_xlabel("x")
    axes[0].set_ylabel("y"); return fig


@figure
def forest_tradeoff():
    from sklearn.ensemble import RandomForestRegressor as F
    r = np.random.default_rng(0); M = range(1, 11); S, Q = np.zeros(10), np.zeros(10)
    def d(n): X = r.normal(size=(n, 10)); return X, 3 * X[:, 0] + X[:, 1:].sum(1) + r.normal(0, 1, n)
    for s in range(4):
        (X, y), (Z, t) = d(300), d(2000)
        for i, m in enumerate(M): f = F(150, max_features=m, random_state=s, n_jobs=2).fit(X, y); S[i] += np.mean([np.mean((e.predict(Z) - t)**2) for e in f.estimators_[:30]]) / 4; Q[i] += np.mean((f.predict(Z) - t)**2) / 4
    fig, axes = plt.subplots(1, 2, figsize=(8.8, 3.3))
    for ax, v, c, n in zip(axes, (S, Q), (ORANGE, BLUE), ("single tree", "forest")): ax.plot(M, v, "o-", color=c, lw=2.2); ax.set_title(n); ax.set_xlabel("features per node $m$"); ax.set_xticks(range(1, 11))
    axes[0].set_ylabel("mean squared error"); return fig


def _dia():
    from sklearn.datasets import load_diabetes
    from sklearn.ensemble import RandomForestRegressor as F
    from sklearn.model_selection import train_test_split
    X, y = load_diabetes(return_X_y=True, as_frame=True, scaled=False); X["random"] = np.random.default_rng(0).normal(size=442); A, B, a, b = train_test_split(X, y, test_size=.4, random_state=0); return A, B, a, b, F(300, max_features=.5, random_state=0, n_jobs=2).fit(A, a)


@figure
def two_importances():
    from sklearn.inspection import permutation_importance as pi
    A, B, a, b, f = _dia(); p = pi(f, B, b, n_repeats=20, random_state=0, scoring="neg_mean_squared_error").importances_mean; fig, axes = plt.subplots(1, 2, figsize=(8.8, 4)); g = f.feature_importances_; o = np.argsort(g); n = A.columns[o]
    for ax, v, t in zip(axes, (g[o], p[o]), ("sum of the gains (training data)", "permutation (new data)")): ax.barh(n, v, color=[ORANGE if k == "random" else BLUE for k in n], height=.66); ax.set_title(t); ax.grid(axis="y", visible=False); ax.tick_params(axis="y", length=0, colors=INK); ax.axvline(0, color=INK, lw=1)
    axes[1].set_xlabel("increase of the squared error"); axes[0].set_xlabel("share"); return fig


@figure
def partial_dependence():
    A, B, a, b, f = _dia(); g = np.linspace(18, 40, 45); C = []
    for v in g: Z = B.copy(); Z["bmi"] = v; C.append(f.predict(Z))
    C = np.array(C); fig, ax = plt.subplots(figsize=(7.2, 3.8)); ax.plot(g, C[:, ::3], color="#a9c9f3", lw=.9); ax.plot(g, C.mean(1), color=BLUE, lw=3.2); ax.plot(B["bmi"], np.full(len(B), 52), "|", color=MUTED, ms=7); ax.set_xlim(18, 40.3); ax.set_xlabel("body mass index"); ax.set_ylabel("predicted progression"); return fig


@figure
def adaboost_rounds():
    from matplotlib.colors import ListedColormap
    from sklearn.datasets import make_moons
    from sklearn.tree import DecisionTreeClassifier as T
    X, c = make_moons(250, noise=.25, random_state=0); y = 2 * c - 1; d = np.full(250, 1 / 250); a, b = np.meshgrid(np.linspace(-1.9, 2.9, 260), np.linspace(-1.4, 1.9, 200)); G = np.c_[a.ravel(), b.ravel()]; F = np.zeros(len(G)); fig, axes = plt.subplots(1, 3, figsize=(9.2, 2.8)); i = 0
    for k in range(1, 51):
        h = T(max_depth=1, random_state=0).fit(X, y, sample_weight=d); w = h.predict(X) != y; e = d[w].sum(); v = .5 * np.log((1 - e) / e); d = d * np.exp(np.where(w, v, -v)); d /= d.sum(); F += v * h.predict(G)
        if k in (1, 3, 50): ax = axes[i]; i += 1; z = (F > 0).reshape(a.shape) * 1; ax.pcolormesh(a, b, z, cmap=ListedColormap(["#dbe9fb", "#fde3d5"]), shading="nearest", rasterized=True); ax.scatter(*X.T, c=[BLUE if q < 0 else ORANGE for q in y], s=np.clip(d * 250 * 12, 1, 130), alpha=.85); ax.set_title(f"{k} round" + "s" * (k > 1)); ax.grid(False); ax.set_xticks([]); ax.set_yticks([]); ax.set_xlim(-1.9, 2.9); ax.set_ylim(-1.4, 1.9)
    return fig


@figure
def boosting_rounds():
    from sklearn.tree import DecisionTreeRegressor as T
    f = lambda x: np.sin(6 * x) + .5 * x; r = np.random.default_rng(0); x = r.uniform(0, 1, 200)[:, None]; y = f(x[:, 0]) + r.normal(0, .3, 200); g = np.linspace(0, 1, 500)[:, None]; F, G = np.full(200, y.mean()), np.full(500, y.mean()); fig, axes = plt.subplots(1, 3, figsize=(9.2, 3), sharey=True); i = 0
    for k in range(1, 201):
        t = T(max_depth=2).fit(x, y - F); F += .2 * t.predict(x); G += .2 * t.predict(g)
        if k in (1, 10, 200): ax = axes[i]; i += 1; ax.plot(x, y, "o", color="#a9c9f3", ms=3); ax.plot(g, f(g[:, 0]), color=INK, ls=(0, (4, 3)), lw=1.4); ax.plot(g, G, color=ORANGE, lw=2.2); ax.set_title(f"{k} round" + "s" * (k > 1)); ax.set_xlabel("x")
    axes[0].set_ylabel("y"); return fig


@figure
def learning_rate_rounds():
    from sklearn.ensemble import GradientBoostingRegressor as B
    r = np.random.default_rng(0)
    def d(n): X = r.uniform(0, 1, (n, 5)); return X, np.sin(6 * X[:, 0]) + 2 * X[:, 1] * X[:, 2] + r.normal(0, .3, n)
    (X, y), (Z, t) = d(600), d(4000); fig, ax = plt.subplots(figsize=(7.2, 3.6))
    for e, c, q in ((1., ORANGE, (62, .252)), (.1, BLUE, (250, .148)), (.02, AQUA, (105, .30))): v = [np.mean((t - p)**2) for p in B(n_estimators=600, learning_rate=e, random_state=0).fit(X, y).staged_predict(Z)]; ax.plot(range(1, 601), v, color=c, lw=2.2); ax.text(*q, f"rate {e:g}")
    ax.axhline(.09, color=MUTED, ls=(0, (4, 3)), lw=1.3); ax.text(600, .068, "variance of the noise", ha="right", color=MUTED); ax.set_ylim(.055, .42); ax.set_xlim(0, 605); ax.set_xlabel("rounds"); ax.set_ylabel("error on new data"); return fig


@figure
def histogram_split():
    r = np.random.default_rng(0); n = 6000; x = r.uniform(0, 1, n); y = np.where(x > .62, 1., -.5) + .6 * x + r.normal(0, 1.5, n); y -= y.mean(); o = np.argsort(x); G = np.cumsum(y[o])[:-1]; k = np.arange(1, n); q = .5 * (G**2 / k + G**2 / (n - k)); e = np.linspace(0, 1, 33); b = np.bincount(np.digitize(x, e) - 1, y, 32); c = np.bincount(np.digitize(x, e) - 1, minlength=32); C, N = np.cumsum(b)[:-1], np.cumsum(c)[:-1]; fig, ax = plt.subplots(2, 1, figsize=(7.2, 4.6), sharex=True); ax[0].bar(e[:-1] + 1 / 64, b, width=.026, color=[BLUE if v < 0 else ORANGE for v in b]); ax[0].axhline(0, color=INK, lw=1); ax[0].set_ylabel("sum of $-g$"); ax[1].plot((x[o][1:] + x[o][:-1]) / 2, q, color="#a9c9f3", lw=1.8); ax[1].plot(e[1:-1], .5 * (C**2 / N + C**2 / (n - N)), "o", color=BLUE, ms=5); ax[1].set_ylabel("gain"); ax[1].set_xlabel("feature"); return fig


@figure
def early_stopping():
    import lightgbm as L
    from sklearn.model_selection import train_test_split
    r = np.random.default_rng(0); X = r.uniform(0, 1, (1500, 10)); y = 10 * np.sin(np.pi * X[:, 0] * X[:, 1]) + 20 * (X[:, 2] - .5)**2 + 10 * X[:, 3] + 5 * X[:, 4] + r.normal(0, 2, 1500); A, V, a, v = train_test_split(X, y, test_size=.2, random_state=0); m = L.LGBMRegressor(n_estimators=400, verbose=-1, n_jobs=2, deterministic=True, force_row_wise=True).fit(A, a, eval_X=(A, V), eval_y=(a, v), eval_metric="l2"); T, E = (np.array(m.evals_result_[k]["l2"]) for k in sorted(m.evals_result_)); k = int(E.argmin()) + 1; fig, ax = plt.subplots(figsize=(7.2, 3.5)); n = np.arange(1, 401); ax.plot(n, T, color=BLUE, lw=2.2); ax.plot(n, E, color=ORANGE, lw=2.2); ax.axvline(k, color=INK, lw=1.2, ls=(0, (1, 2))); ax.axvline(k + 50, color=INK, lw=1.3, ls=(0, (5, 3))); ax.set_ylim(0, 14); ax.set_xlim(0, 300); ax.set_xlabel("rounds"); ax.set_ylabel("mean squared error"); ax.text(k + 54, 11, "stop"); ax.text(k - 3, 11, f"minimum", ha="right"); ax.text(230, 6.7, "validation data"); ax.text(230, 1.5, "training data"); return fig


@figure
def k_means_steps():
    r = np.random.default_rng(0); X = np.vstack([r.normal(m, .8, (100, 2)) for m in ([0, 0], [4, 1], [1.5, 4])]); M = X[[3, 12, 40]].copy(); fig, axes = plt.subplots(1, 3, figsize=(9.2, 3.2), sharex=True, sharey=True); i = 0
    for k in range(7):
        c = ((X[:, None] - M)**2).sum(2).argmin(1)
        if k in (0, 1, 6): ax = axes[i]; i += 1; ax.scatter(*X.T, c=[(BLUE, ORANGE, AQUA)[j] for j in c], s=12, alpha=.75); ax.plot(*M.T, "X", color=INK, ms=11, mec="white"); ax.set_title(("start", "after 1 round", "after 6 rounds")[i - 1]); ax.set_aspect("equal")
        M = np.array([X[c == j].mean(0) for j in range(3)])
    return fig


@figure
def k_means_failures():
    from sklearn.cluster import KMeans
    from sklearn.datasets import make_moons
    r = np.random.default_rng(0); D = [np.vstack([r.normal(0, 1, (200, 2)) * [5, .5] + [0, m] for m in (0, 4)]), np.vstack([r.normal([0, 0], 2.5, (400, 2)), r.normal([7, 0], .5, (40, 2))]), make_moons(400, noise=.06, random_state=0)[0]]; fig, axes = plt.subplots(1, 3, figsize=(9.2, 3))
    for ax, X, t in zip(axes, D, ("elongated", "different extent", "half moons")): m = KMeans(2, n_init=10, random_state=0).fit(X); ax.scatter(*X.T, c=[BLUE if j else ORANGE for j in m.labels_], s=9, alpha=.8); ax.plot(*m.cluster_centers_.T, "X", color=INK, ms=11, mec="white"); ax.set_title(t); ax.set_xticks([]); ax.set_yticks([]); ax.grid(False)
    return fig


@figure
def choosing_k():
    from sklearn.cluster import KMeans
    from sklearn.metrics import silhouette_score
    r = np.random.default_rng(0); C = np.array([[0, 0], [5, 0], [0, 5], [5, 5]]); l = r.integers(0, 4, 400); S = (("clear", C[l] + r.normal(0, .7, (400, 2)), BLUE), ("overlapping", C[l] + r.normal(0, 1.6, (400, 2)), ORANGE), ("no groups", r.uniform(-1, 6, (400, 2)), AQUA)); fig, axes = plt.subplots(1, 3, figsize=(9.6, 3.3)); K = range(1, 9)
    for n, X, c in S:
        m = [KMeans(k, n_init=4, random_state=0).fit(X) for k in K]; J = np.array([q.inertia_ for q in m]); axes[0].plot(K, J / J[0], "o-", color=c, lw=2, ms=4); axes[1].plot(K[1:], [silhouette_score(X, q.labels_) for q in m[1:]], "o-", color=c, lw=2, ms=4)
        R = np.mean([[np.log(KMeans(k, n_init=1, random_state=0).fit(u).inertia_) for k in K] for u in (r.uniform(X.min(0), X.max(0), X.shape) for _ in range(8))], 0); g = R - np.log(J); axes[2].plot(K, g, "o-", color=c, lw=2, ms=4); q = {"clear": (5.3, 1.27), "overlapping": (4.6, .74), "no groups": (4.6, .05)}[n]; axes[2].text(*q, n)
    for ax, t in zip(axes, ("inertia (relative)", "mean silhouette", "gap statistic")): ax.set_title(t); ax.set_xlabel("number of clusters $k$"); ax.set_xticks(K)
    axes[1].set_ylim(0, .8); axes[2].set_ylim(-.2, 1.45); axes[0].set_ylim(0, 1.05); return fig


@figure
def mixture_density():
    from scipy.stats import norm
    from sklearn.mixture import GaussianMixture
    r = np.random.default_rng(0); z = r.random(1000) < .4; x = np.where(z, r.normal(179, 7, 1000), r.normal(165, 6.5, 1000)); g = GaussianMixture(2, n_init=3, tol=1e-9, max_iter=5000, random_state=0).fit(x[:, None]); o = np.argsort(g.means_[:, 0]); t = np.linspace(145, 202, 400); fig, ax = plt.subplots(2, 1, figsize=(7.2, 4.8), sharex=True, height_ratios=[1.9, 1]); ax[0].hist(x, 40, density=True, color="#dfe5ec"); P = [g.weights_[k] * norm.pdf(t, g.means_[k, 0], g.covariances_[k, 0, 0]**.5) for k in o]
    for p, c in zip(P, (BLUE, ORANGE)): ax[0].plot(t, p, color=c, lw=2.2)
    ax[0].plot(t, sum(P), color=INK, lw=1.6, ls=(0, (4, 3))); ax[1].plot(t, P[1] / sum(P), color=ORANGE, lw=2.2); ax[0].set_ylabel("density"); ax[1].set_ylabel("responsibility"); ax[1].set_xlabel("height in cm"); ax[0].text(146, .031, "component 1"); ax[0].text(187, .016, "component 2"); return fig


@figure
def dbscan_points():
    from sklearn.cluster import DBSCAN
    from sklearn.datasets import make_moons
    r = np.random.default_rng(0); fig, (a, b) = plt.subplots(1, 2, figsize=(9.2, 3.8), width_ratios=[1, 1.35]); Q = np.array([[1, 1], [1.5, 1.35], [1.75, .8], [1.25, .55], [2.15, 1.25], [2.75, 1.5], [3.9, .45]]); d = np.sqrt(((Q[:, None] - Q)**2).sum(2)); G = "#9aa7b5"
    for i, c in ((1, BLUE), (5, ORANGE), (6, G)): a.add_patch(plt.Circle(Q[i], .75, fc=c, alpha=.13)); a.add_patch(plt.Circle(Q[i], .75, fc="none", ec=c, lw=1.6))
    core = (d <= .75).sum(1) >= 4; brd = ~core & (d[:, core] <= .75).any(1); a.scatter(*Q.T, c=[BLUE if k else ORANGE if q else G for k, q in zip(core, brd)], s=60, zorder=3); a.set_aspect("equal"); a.set_xlim(0, 4.8); a.set_ylim(-.5, 2.6); a.set_xticks([]); a.axis("off")
    M, _ = make_moons(400, noise=.07, random_state=0); X = np.vstack([M, r.uniform([-1.5, -1], [2.5, 1.5], (40, 2))]); c = DBSCAN(eps=.15, min_samples=6).fit_predict(X); b.scatter(*X.T, c=[(BLUE, ORANGE, AQUA)[k % 3] if k >= 0 else G for k in c], s=14); b.set_aspect("equal"); b.axis("off"); return fig


@figure
def k_distance():
    from sklearn.datasets import make_moons
    r = np.random.default_rng(0); M, _ = make_moons(400, noise=.07, random_state=0); X = np.vstack([M, r.uniform([-1.5, -1], [2.5, 1.5], (40, 2))]); d = np.sort(np.sort(np.sqrt(((X[:, None] - X)**2).sum(2)), 1)[:, 5]); fig, ax = plt.subplots(figsize=(7, 3.2)); ax.plot(d, color=BLUE, lw=2.4); ax.axhline(.15, color=INK, lw=1.3, ls=(0, (4, 3))); ax.text(5, .165, "$\\varepsilon$ = 0.15"); ax.set_ylim(0, .7); ax.set_xlabel("points in ascending order"); ax.set_ylabel("distance to neighbour 6"); return fig


@figure
def dendrogram():
    from scipy.cluster.hierarchy import dendrogram as dg, linkage
    r = np.random.default_rng(4); X = np.vstack([r.normal(m, .55, (k, 2)) for m, k in (((0, 0), 4), ((3.6, .4), 3), ((1.6, 3.4), 3))]); Z = linkage(X, "average"); fig, (a, b) = plt.subplots(1, 2, figsize=(9, 3.7)); a.scatter(*X.T, color=BLUE, s=34, zorder=3)
    for i, p in enumerate(X): a.annotate(str(i + 1), p, xytext=(6, -11 if i == 0 else 4), textcoords="offset points")
    a.set_aspect("equal"); a.margins(.12); a.set_xlabel("$x_1$"); a.set_ylabel("$x_2$"); dg(Z, labels=[str(i + 1) for i in range(10)], ax=b, color_threshold=0, above_threshold_color=BLUE); h = (Z[-3, 2] + Z[-2, 2]) / 2; b.axhline(h, color=INK, ls=(0, (4, 3)), lw=1.4); b.set_ylabel("height"); b.set_xlabel("point"); b.grid(axis="x", visible=False); return fig


@figure
def spirals_embedding():
    from scipy.linalg import eigh
    from sklearn.cluster import KMeans
    r = np.random.default_rng(0); t = np.sqrt(r.uniform(.06, 1, 400)) * 2 * np.pi; y = np.arange(400) % 2; X = np.c_[t * np.cos(t + np.pi * y), t * np.sin(t + np.pi * y)] + r.normal(0, .4, (400, 2)); D = ((X[:, None] - X)**2).sum(2); np.fill_diagonal(D, np.inf); W = np.zeros_like(D); W[np.arange(400)[:, None], np.argsort(D, 1)[:, :10]] = 1; W = np.maximum(W, W.T); s = 1 / np.sqrt(W.sum(1)); U = eigh(np.eye(400) - s[:, None] * W * s, subset_by_index=[0, 2])[1]; V = U[:, :2] / np.linalg.norm(U[:, :2], axis=1, keepdims=True); c = KMeans(2, n_init=10, random_state=0).fit_predict(V); C = [BLUE if k else ORANGE for k in c]; fig, (a, b) = plt.subplots(1, 2, figsize=(9, 4)); a.scatter(*X.T, c=C, s=12); a.set_aspect("equal"); a.set_xlabel("$x_1$"); a.set_ylabel("$x_2$"); b.scatter(s * U[:, 1], s * U[:, 2], c=C, s=12); b.set_xlabel("second eigenvector"); b.set_ylabel("third eigenvector"); b.locator_params(nbins=5); return fig


@figure
def digits_pca():
    from sklearn.datasets import load_digits
    X = load_digits().data; m = X.mean(0); _, s, V = np.linalg.svd(X - m, full_matrices=False); q = np.cumsum(s**2) / (s**2).sum(); fig = plt.figure(figsize=(9.2, 3.1)); g = fig.add_gridspec(1, 6, width_ratios=[3.1, 1, 1, 1, 1, 1]); a = fig.add_subplot(g[0]); a.plot(range(1, 65), q, color=BLUE, lw=2.3); k = int(np.searchsorted(q, .9)) + 1; a.plot([k, k], [0, q[k - 1]], color=INK, ls=(0, (4, 3)), lw=1.2); a.text(k + 1.5, .1, f"90% with {k}"); a.set_ylim(0, 1.03); a.set_xlim(0, 65); a.set_xlabel("components"); a.set_ylabel("share of the variance")
    for i, k in enumerate((2, 10, 20, 40, 64)): b = fig.add_subplot(g[i + 1]); z = m + (X[5] - m) @ V[:k].T @ V[:k]; b.imshow(z.reshape(8, 8), cmap="gray_r", vmin=0, vmax=16); b.set_xticks([]); b.set_yticks([]); b.grid(False); b.set_title(str(k) if k < 64 else "original")
    return fig


@figure
def pca_nmf_parts():
    from sklearn.datasets import load_digits
    from sklearn.decomposition import NMF
    from matplotlib.colors import LinearSegmentedColormap as L
    X = load_digits().data; V = np.linalg.svd(X - X.mean(0), full_matrices=False)[2][:8]; H = NMF(8, init="nndsvda", max_iter=1000, random_state=0).fit(X).components_; fig, ax = plt.subplots(2, 8, figsize=(9.2, 2.7)); cm = L.from_list("d", [BLUE, "white", ORANGE])
    for j in range(8): ax[0, j].imshow(V[j].reshape(8, 8), cmap=cm, vmin=-.4, vmax=.4); ax[1, j].imshow(H[j].reshape(8, 8), cmap="gray_r")
    for q in ax.ravel(): q.set_xticks([]); q.set_yticks([]); q.grid(False)
    ax[0, 0].set_ylabel("PCA"); ax[1, 0].set_ylabel("NMF"); return fig


@figure
def digits_maps():
    from sklearn.datasets import load_digits
    from sklearn.decomposition import PCA
    from sklearn.manifold import TSNE
    X, y = load_digits(return_X_y=True); fig, axes = plt.subplots(1, 2, figsize=(9.2, 4.6)); cm = plt.get_cmap("tab10")
    for ax, Y, t in zip(axes, (PCA(2).fit_transform(X), TSNE(init="pca", random_state=0, n_jobs=2).fit_transform(X)), ("principal components", "t-SNE")):
        ax.scatter(*Y.T, c=cm(y), s=5, alpha=.6); ax.set_title(t); ax.axis("off")
        for k in range(10): label(ax, np.median(Y[y == k], 0), str(k), ha="center", va="center", fontsize=13, fontweight="bold")
    return fig


@figure
def perplexity_noise():
    from sklearn.manifold import TSNE
    X = np.random.default_rng(0).normal(size=(300, 20)); fig, axes = plt.subplots(1, 3, figsize=(9.2, 3.1))
    for ax, p in zip(axes, (3, 30, 100)): ax.scatter(*TSNE(perplexity=p, init="pca", random_state=0, n_jobs=2).fit_transform(X).T, color=BLUE, s=10); ax.set_title(f"perplexity {p}"); ax.set_xticks([]); ax.set_yticks([]); ax.grid(False)
    return fig


@figure
def umap_settings():
    import umap
    from sklearn.datasets import load_digits
    X, y = load_digits(return_X_y=True); fig, axes = plt.subplots(1, 3, figsize=(9.4, 3.5)); cm = plt.get_cmap("tab10")
    for ax, (k, d) in zip(axes, ((5, .1), (15, .1), (50, .6))):
        Y = umap.UMAP(n_neighbors=k, min_dist=d, random_state=0, n_jobs=1, compatibility_layout=True).fit_transform(X); ax.scatter(*Y.T, c=cm(y), s=4, alpha=.6); ax.set_title(f"{k} neighbours, min_dist {d}"); ax.axis("off")
        for q in range(10): ax.annotate(str(q), np.median(Y[y == q], 0), xytext=(13, 9), textcoords="offset points", ha="center", va="center", fontsize=11, fontweight="bold")
    return fig


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name in sys.argv[1:] or FIGS:
        fig = FIGS[name](); fig.tight_layout(); fig.savefig(OUT / f"{name}.png", dpi=160, facecolor="white"); plt.close(fig); print(name)
