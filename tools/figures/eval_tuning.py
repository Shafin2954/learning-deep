#!/usr/bin/env python3
"""Draw the explanatory figures of the Evaluation, Tuning & Interpretability course.

    python tools/figures/eval_tuning.py            # all figures
    python tools/figures/eval_tuning.py roc-curve # only these

Files go to web/public/figures/eval-tuning/<name>.png. Names describe the picture, not the
chapter number, so renumbering a course never breaks a link.
"""
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "web/public/figures/eval-tuning"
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
def precision_base_rate():
    b = np.logspace(-3.3, -.01, 200); fig, ax = plt.subplots(figsize=(7.4, 3.6))
    for f, c in ((.01, AQUA), (.07, BLUE), (.2, ORANGE)): p = b * .75 / (b * .75 + (1 - b) * f); ax.plot(b, p, color=c, lw=2.2); k = np.argmin(abs(p - .5)); ax.text(b[k] * 1.12, .44, f"{f:.0%}", fontsize=10.5)
    ax.set_xscale("log"); ax.set_xticks([.001, .01, .1, .5], ["0.1%", "1%", "10%", "50%"]); ax.minorticks_off(); ax.set_xlabel("base rate (the numbers are the false positive rates)"); ax.set_ylabel("precision"); return fig


@figure
def roc_curve():
    from scipy.stats import norm
    fig, (a, b) = plt.subplots(1, 2, figsize=(9.2, 3.8), gridspec_kw=dict(width_ratios=[1.25, 1])); x = np.linspace(-3.5, 5, 300); a.fill_between(x, norm.pdf(x), color=BLUE, alpha=.35, lw=0); a.fill_between(x, norm.pdf(x, 1.6), color=ORANGE, alpha=.4, lw=0); a.axvline(1, color=INK, lw=1.4); a.text(1.08, .44, "threshold"); a.text(-2.9, .3, "negative"); a.text(2.75, .3, "positive"); a.set_ylim(0, .48); a.set_yticks([]); a.set_xlabel("score")
    t = np.linspace(-6, 9, 600)
    for d, c, w in ((1.6, BLUE, 2.6), (3, AQUA, 1.8), (0, "#9aa5b1", 1.5)): b.plot(norm.sf(t), norm.sf(t, d), color=c, lw=w)
    b.plot(norm.sf(1), norm.sf(1, 1.6), "o", color=INK, ms=7); b.set_xlabel("false positive rate"); b.set_ylabel("recall"); b.set_aspect("equal"); b.text(.52, .44, "no information", rotation=45, rotation_mode="anchor", color=MUTED, fontsize=10); return fig


@figure
def crossing_roc():
    from scipy.stats import norm
    t = np.linspace(-6, 9, 800); f = norm.sf(t); fig, ax = plt.subplots(figsize=(4.9, 4.3)); ax.plot(f, .5 * norm.sf(t, 4) + .5 * f, color=BLUE, lw=2.4); ax.plot(f, norm.sf(t, .954), color=ORANGE, lw=2.4); ax.plot([0, 1], [0, 1], color="#9aa5b1", lw=1.2); ax.annotate("half obvious", (.05, .53), (0, .74), arrowprops=dict(arrowstyle="-", color=MUTED, lw=.9)); ax.text(.5, .9, "weak for all", ha="right"); ax.set_xlabel("false positive rate"); ax.set_ylabel("recall"); ax.set_aspect("equal"); return fig


@figure
def roc_pr_rare():
    r = np.random.default_rng(0); n = 100000; y = np.zeros(n, int); y[:300] = 1; s = r.normal(2.3 * y, 1); o = np.argsort(-s); tp = np.cumsum(y[o]); fp = np.cumsum(1 - y[o]); k = np.arange(1, n + 1); fig, (a, b) = plt.subplots(1, 2, figsize=(8.8, 3.9)); a.plot(fp / fp[-1], tp / 300, color=BLUE, lw=2.3); a.plot([0, 1], [0, 1], color="#9aa5b1", lw=1.2); a.set_xlabel("false positive rate"); a.set_ylabel("recall"); b.plot((tp / 300)[10:], (tp / k)[10:], color=BLUE, lw=2); b.axhline(.003, color="#9aa5b1", lw=1.5); b.annotate("no information: 0.3%", (.9, .006), (.98, .17), ha="right", color=MUTED, arrowprops=dict(arrowstyle="-", color=MUTED, lw=.9)); b.set_ylim(0, 1); b.set_xlabel("recall"); b.set_ylabel("precision"); a.set_title("ROC"); b.set_title("precision–recall"); return fig


@figure
def digits_confusion():
    from sklearn.datasets import load_digits
    from sklearn.linear_model import LogisticRegression
    from sklearn.metrics import confusion_matrix
    from sklearn.model_selection import cross_val_predict
    X, y = load_digits(return_X_y=True); r = np.random.default_rng(0); k = r.random(len(y)) < np.where(y == 1, 1., np.where(y == 8, .3, .6)); X, y = X[k][:, 2::5] / 16, y[k]; M = confusion_matrix(y, cross_val_predict(LogisticRegression(alpha=.1, max_iter=2000), X, y, cv=5)); Q = M / M.sum(1, keepdims=True)
    from matplotlib.colors import LinearSegmentedColormap
    fig, ax = plt.subplots(figsize=(5.8, 5.1)); ax.imshow(Q, cmap=LinearSegmentedColormap.from_list("b", ["white", "#0f4fa8"]), vmin=0, vmax=1); ax.grid(False); ax.set_xticks(range(10)); ax.set_yticks(range(10)); ax.set_xlabel("predicted digit"); ax.set_ylabel("true digit")
    for i in range(10):
        for j in range(10):
            if Q[i, j] >= .02: ax.text(j, i, f"{100 * Q[i, j]:.0f}", ha="center", va="center", color="white" if Q[i, j] > .5 else INK, fontsize=9.5)
    for s in ax.spines.values(): s.set_visible(False)
    return fig


@figure
def best_constants():
    r = np.random.default_rng(0); y = np.exp(r.normal(12.3, .7, 200000)); s = np.sort(y); w = np.cumsum(1 / s); v = [("MAPE", s[np.searchsorted(w, w[-1] / 2)]), ("MAE, RMSLE", np.median(y)), ("RMSE", y.mean()), ("pinball 0.9", np.quantile(y, .9))]
    fig, ax = plt.subplots(figsize=(8.2, 3.6)); x = np.linspace(1e3, 9e5, 400); d = np.exp(-(np.log(x) - 12.3)**2 / (2 * .49)) / x; ax.fill_between(x / 1e3, d / d.max(), color=BLUE, alpha=.22, lw=0); ax.plot(x / 1e3, d / d.max(), color=BLUE, lw=1.6)
    for (n, c), h in zip(v, (1.3, 1.18, 1.06, .5)): ax.plot([c / 1e3] * 2, [0, h], color=ORANGE, lw=1.8); ax.text(c / 1e3 + 8, h - .03, f"{n}: {c / 1e3:.0f}", va="center")
    ax.set_yticks([]); ax.set_ylim(0, 1.38); ax.set_xlim(0, 900); ax.set_xlabel("price in thousand euros"); return fig


@figure
def rank_weights():
    i = np.arange(1, 16); fig, ax = plt.subplots(figsize=(7.6, 3.5)); ax.plot(i, np.where(i <= 10, 1., 0), "o-", color=AQUA, lw=2, ms=5); ax.plot(i, 1 / np.log2(i + 1), "o-", color=BLUE, lw=2, ms=5); ax.plot(i, 1 / i, "o-", color=ORANGE, lw=2, ms=5); ax.text(7.1, 1.05, "precision at 10"); ax.text(4.2, .5, "NDCG"); ax.text(1.55, .16, "reciprocal rank"); ax.set_ylim(0, 1.16); ax.set_xticks(i[::2]); ax.set_xlabel("place in the list"); ax.set_ylabel("weight"); return fig


@figure
def interval_width():
    n = np.logspace(1.7, 5, 100); fig, ax = plt.subplots(figsize=(7.4, 3.6))
    for p, c, o in ((.7, ORANGE, 1.06), (.87, BLUE, 1), (.97, AQUA, .9)): w = 196 * np.sqrt(p * (1 - p) / n); ax.plot(n, w, color=c, lw=2.2); ax.text(1.12e5, w[-1] * o, f"{p:.0%}", va="center")
    ax.set_xscale("log"); ax.set_yscale("log"); ax.set_yticks([.1, .3, 1, 3, 10], ["0.1", "0.3", "1", "3", "10"]); ax.set_xticks([100, 1000, 10000, 100000], ["100", "1,000", "10,000", "100,000"]); ax.minorticks_off(); ax.set_xlim(50, 2e5); ax.set_xlabel("number of test cases"); ax.set_ylabel("± percentage points"); return fig


@figure
def expected_cost_lines():
    p = np.linspace(0, .12, 50); fig, ax = plt.subplots(figsize=(7.2, 3.5)); ax.plot(100 * p, 5000 * p, color=ORANGE, lw=2.4); ax.plot(100 * p, 200 + 0 * p, color=BLUE, lw=2.4); ax.axvline(4, color=MUTED, lw=1, ls=":"); ax.plot(4, 200, "o", color=INK, ms=7, zorder=5); ax.text(8.6, 470, "do nothing", ha="right"); ax.text(9.6, 222, "service"); ax.text(4.15, 30, "threshold 4%"); ax.set_ylim(0, 620); ax.set_xlim(0, 12); ax.set_xlabel("probability of a failure in percent"); ax.set_ylabel("expected cost in euros"); return fig





@figure
def three_actions():
    p = np.linspace(0, 1, 100); fig, ax = plt.subplots(figsize=(7.4, 3.6)); ax.plot(p, 20 * p, color=ORANGE, lw=2.3); ax.plot(p, 5 * (1 - p), color=BLUE, lw=2.3); ax.plot(p, 1 + 0 * p, color=AQUA, lw=2.3); ax.set_ylim(0, 6); ax.set_xlim(0, 1)
    for x in (.05, .8): ax.axvline(x, color=MUTED, lw=1, ls=":"); ax.plot(x, 1, "o", color=INK, ms=6, zorder=5)
    ax.text(.285, 5.2, "no"); ax.text(.52, 2.7, "yes"); ax.text(.42, 1.15, "ask a person", ha="center"); ax.set_xticks([0, .05, .2, .4, .6, .8, 1], ["0", "5%", "20%", "40%", "60%", "80%", "100%"]); ax.set_xlabel("probability"); ax.set_ylabel("expected cost"); return fig


@figure
def reliability_models():
    from sklearn.ensemble import HistGradientBoostingClassifier, RandomForestClassifier
    from sklearn.linear_model import LogisticRegression
    from sklearn.naive_bayes import GaussianNB
    r = np.random.default_rng(0)
    def data(n): Z = r.normal(size=(n, 3)); X = np.column_stack([Z, Z[:, :1] + .3 * r.normal(size=(n, 3)), r.normal(size=(n, 4))]); q = 1 / (1 + np.exp(-(1.5 * Z[:, 0] + Z[:, 1] * Z[:, 2] - 1))); return X, (r.random(n) < q).astype(int)
    A, _, B = data(3000), data(2000), data(20000); fig, axes = plt.subplots(1, 4, figsize=(9.8, 2.9), sharey=True)
    for ax, (t, m) in zip(axes, (("logistic regression", LogisticRegression()), ("naive Bayes", GaussianNB()), ("random forest", RandomForestClassifier(200, min_samples_leaf=2, random_state=0)), ("boosting, 1,000 rounds", HistGradientBoostingClassifier(max_iter=1000, learning_rate=.1, early_stopping=False, random_state=0)))):
        p = m.fit(*A).predict_proba(B[0])[:, 1]; g = np.minimum((p * 10).astype(int), 9); h = np.bincount(g, minlength=10) / len(g); ax.bar(np.arange(10) / 10 + .05, h, .085, color="#cfd6dd"); ax.plot([0, 1], [0, 1], color=MUTED, lw=1, ls=":"); k = [j for j in range(10) if (g == j).sum() > 30]; ax.plot([p[g == j].mean() for j in k], [B[1][g == j].mean() for j in k], "o-", color=BLUE, lw=2, ms=4.5); ax.set_title(t, fontsize=10.5); ax.set_xlabel("predicted"); ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.set_xticks([0, .5, 1])
    axes[0].set_ylabel("observed"); return fig


@figure
def prior_correction():
    p = np.linspace(.001, .999, 300); fig, ax = plt.subplots(figsize=(5.2, 4)); ax.plot([0, 1], [0, 1], color="#9aa5b1", lw=1.2)
    for b, c, x in ((.2, AQUA, .62), (.05, BLUE, .8), (.01, ORANGE, .925)): o = p / (1 - p) * b / (1 - b); v = o / (1 + o); ax.plot(p, v, color=c, lw=2.3)
    ax.text(.47, .3, "20%", ha="right"); ax.text(.79, .2, "5%", ha="right"); ax.text(.72, .04, "1%", ha="right"); ax.text(.36, .42, "50%", ha="right", color=MUTED); ax.set_xlabel("probability after balanced training"); ax.set_ylabel("corrected probability"); ax.set_xlim(0, 1); ax.set_ylim(0, 1); return fig


@figure
def selection_leak():
    from sklearn.feature_selection import SelectKBest, f_classif
    from sklearn.linear_model import LogisticRegression
    from sklearn.model_selection import StratifiedKFold, cross_val_score
    from sklearn.pipeline import make_pipeline
    r = np.random.default_rng(1); m = [20, 60, 200, 600, 2000, 6000]; A, B = [], []; cv = StratifiedKFold(5, shuffle=True, random_state=0); y = np.repeat([0, 1], 50)
    for k in m:
        a, b = [], []
        for _ in range(8): X = r.normal(size=(100, k)); a.append(cross_val_score(LogisticRegression(), SelectKBest(f_classif, k=20).fit_transform(X, y), y, cv=cv).mean()); b.append(cross_val_score(make_pipeline(SelectKBest(f_classif, k=20), LogisticRegression()), X, y, cv=cv).mean())
        A.append(np.mean(a)); B.append(np.mean(b))
    fig, ax = plt.subplots(figsize=(7.2, 3.6)); ax.plot(m, A, "o-", color=ORANGE, lw=2.3); ax.plot(m, B, "o-", color=BLUE, lw=2.3); ax.axhline(.5, color=MUTED, lw=1, ls=":"); ax.set_xscale("log"); ax.set_xticks(m, [f"{v:,}" for v in m]); ax.minorticks_off(); ax.set_ylim(.3, 1); ax.text(600, A[3] + .04, "selected with all data", ha="right"); ax.text(600, .4, "selected inside the folds", ha="center"); ax.set_xlabel("number of random features"); ax.set_ylabel("accuracy"); return fig


@figure
def nested_cv():
    fig, ax = plt.subplots(figsize=(8.6, 3.9)); ax.axis("off"); ax.set_xlim(-1.2, 12.3); ax.set_ylim(-5.4, 1.2); R = lambda x, y, w, c, h=.62: ax.add_patch(plt.Rectangle((x, y), w - .06, h, facecolor=c, edgecolor="white"))
    for i in range(5):
        for j in range(5): R(j, -i, 1, ORANGE if i == j else "#b9cfe8")
        ax.text(-.15, -i + .3, f"{i + 1}", ha="right", va="center")
    ax.text(2.5, .95, "outer folds", ha="center"); ax.text(9.6, .95, "inner folds on the rest of fold 1", ha="center")
    for i in range(4):
        for j in range(4): R(7.6 + j, -i, 1, BLUE if i == j else "#dfe4ea")
    ax.annotate("", (7.4, -.9), (5.2, .2), arrowprops=dict(arrowstyle="-|>", color=MUTED, lw=1.3)); ax.text(9.6, -3.75, "best setting → train on all four parts", ha="center"); ax.annotate("", (1.05, -5.0), (7.3, -4.2), arrowprops=dict(arrowstyle="-|>", color=MUTED, lw=1.3)); ax.text(.95, -5.1, "test once", ha="right", va="center")
    for k, (c, t) in enumerate(((ORANGE, "outer test"), (BLUE, "inner validation"), ("#dfe4ea", "inner training"))): R(5.9 + 2.15 * k + (.35 if k == 2 else 0), -5.25, .35, c, .32); ax.text(6.3 + 2.15 * k + (.35 if k == 2 else 0), -5.1, t, va="center", fontsize=9.5)
    return fig


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name in sys.argv[1:] or FIGS:
        fig = FIGS[name](); fig.tight_layout(); fig.savefig(OUT / f"{name}.png", dpi=160, facecolor="white"); plt.close(fig); print(name)
