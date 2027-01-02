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


@figure
def false_alarms():
    from scipy.stats import t as st
    def cen(X, y): a, b = X[y == 1].mean(0), X[y == 0].mean(0); return a - b, (a @ a - b @ b) / 2
    r = np.random.default_rng(1); n, R = 100, 20; D = []
    for _ in range(300):
        y = np.arange(n) % 2; X = r.normal(size=(n, 10)) + .35 * y[:, None]; d = []
        for _ in range(R):
            for b in np.array_split(r.permutation(n), 5):
                m = np.ones(n, bool); m[b] = False; v = []
                for c in (slice(0, 5), slice(5, 10)): w, k = cen(X[m][:, c], y[m]); v.append(np.mean((X[b][:, c] @ w > k) == y[b]))
                d.append(v[0] - v[1])
        D.append(d)
    D = np.array(D); reps = [1, 2, 3, 5, 10, 20]; fig, ax = plt.subplots(figsize=(7.4, 3.6))
    for q, c, t in ((0, ORANGE, "plain t test"), (.25, BLUE, "corrected test")):
        v = []
        for k in reps: d = D[:, :5 * k]; z = d.mean(1) / (d.std(1, ddof=1) * np.sqrt(1 / (5 * k) + q)); v.append(100 * np.mean(2 * st.sf(abs(z), 5 * k - 1) < .05))
        ax.plot(reps, v, "o-", color=c, lw=2.3); ax.text(10, v[4] + (-9 if q == 0 else 5), t, ha="left" if q == 0 else "center")
    ax.axhline(5, color=MUTED, lw=1, ls=":"); ax.set_xticks(reps); ax.set_ylim(0, 80); ax.set_xlabel("repetitions of the five-fold cross-validation"); ax.set_ylabel("false alarms in %"); return fig


@figure
def winners_curse():
    r = np.random.default_rng(0); N = [200, 500, 1000, 2000, 5000, 10000, 30000]; o, t = [], []
    for n in N: th = r.normal(.8, .008, (3000, 50)); x = r.binomial(n, th) / n; k = x.argmax(1); i = np.arange(3000); o.append(x[i, k].mean() * 100); t.append(th[i, k].mean() * 100)
    fig, ax = plt.subplots(figsize=(7.4, 3.6)); ax.fill_between(N, t, o, color="#fbe3d6", lw=0); ax.plot(N, o, "o-", color=ORANGE, lw=2.3); ax.plot(N, t, "o-", color=BLUE, lw=2.3); ax.axhline(80, color=MUTED, lw=1, ls=":"); ax.set_xscale("log"); ax.set_xticks(N, [f"{v:,}" for v in N]); ax.minorticks_off(); ax.text(560, 84.9, "observed score of the winner"); ax.text(1100, 80.35, "true quality of the winner"); ax.text(200, 79.65, "mean of all models", va="top", color=MUTED); ax.set_ylim(79, 87.5); ax.set_xlabel("number of test cases"); ax.set_ylabel("accuracy in %"); return fig


@figure
def grid_vs_random():
    r = np.random.default_rng(3); g = np.array([.17, .5, .83]); A = np.array([(a, b) for a in g for b in g]); x9 = (np.arange(9) + r.uniform(.15, .85, 9)) / 9; B = np.column_stack([x9, r.permutation(9) / 9 + r.uniform(.02, .09, 9)]); f = lambda x: .25 + .7 * np.exp(-(x - .67)**2 / .008) + .1 * np.sin(5 * x); xs = np.linspace(0, 1, 300)
    fig, ax = plt.subplots(2, 2, figsize=(8.2, 4.7), gridspec_kw=dict(height_ratios=[1, 2.3], hspace=.06), sharex="col")
    for j, (P, t) in enumerate(((A, "grid"), (B, "random"))):
        ax[0, j].plot(xs, f(xs), color=BLUE, lw=2); u = np.unique(P[:, 0]); ax[0, j].plot(u, f(u), "o", color=ORANGE, ms=6); ax[0, j].set_title(t); ax[0, j].set_yticks([]); ax[0, j].grid(False); ax[0, j].set_ylim(0, 1.15); ax[1, j].plot(P[:, 0], P[:, 1], "o", color=ORANGE, ms=8); ax[1, j].vlines(u, 0, 1, color="#f8c9ad", lw=1, zorder=0); ax[1, j].set_xlim(0, 1); ax[1, j].set_ylim(0, 1); ax[1, j].set_xticks([]); ax[1, j].set_yticks([]); ax[1, j].set_xlabel("important setting")
    ax[1, 0].set_ylabel("unimportant setting"); ax[0, 0].set_ylabel("quality"); return fig


@figure
def gp_expected_improvement():
    from scipy.stats import norm
    f = lambda x: np.sin(9 * x) + .8 * np.cos(17 * x) + 1.2 * (x - .6)**2; k = lambda A, B: np.exp(-.5 * (A[:, None] - B[None])**2 / .15**2); X = np.array([.05, .3, .7, .95]); y = f(X); Z = np.linspace(0, 1, 501); K = k(X, X) + 1e-4 * np.eye(4); c = k(X, Z); W = np.linalg.solve(K, c); m = y.mean() + W.T @ (y - y.mean()); s = np.sqrt(np.maximum(1 - (c * W).sum(0), 1e-12)); z = (y.min() - m) / s; e = (y.min() - m) * norm.cdf(z) + s * norm.pdf(z); n = Z[e.argmax()]
    fig, (a, b) = plt.subplots(2, 1, figsize=(8, 4.9), sharex=True, gridspec_kw=dict(height_ratios=[2.5, 1], hspace=.1)); a.fill_between(Z, m - 2 * s, m + 2 * s, color=BLUE, alpha=.17, lw=0); a.plot(Z, m, color=BLUE, lw=2.2); a.plot(Z, f(Z), color=MUTED, lw=1.4, ls="--"); a.plot(X, y, "o", color=INK, ms=7, zorder=5); b.fill_between(Z, e, color=ORANGE, alpha=.3, lw=0); b.plot(Z, e, color=ORANGE, lw=2)
    for q in (a, b): q.axvline(n, color=MUTED, lw=1, ls=":"); q.set_yticks([])
    a.text(n + .012, a.get_ylim()[1] * .86, "next trial"); a.set_ylabel("error"); b.set_ylabel("expected\nimprovement"); b.set_xlabel("setting"); b.set_xlim(0, 1); a.text(.155, 1.62, "prediction"); a.text(.8, 2.0, "true curve", color=MUTED); return fig


@figure
def tpe_densities():
    r = np.random.default_rng(4); x = r.random(30); f = lambda u: (u - .72)**2 + .05 * np.sin(25 * u); y = f(x); o = y.argsort(); g, b = x[o[:6]], x[o[6:]]; z = np.linspace(0, 1, 400); h = .08
    D = lambda p: (np.exp(-.5 * ((z[:, None] - p[None]) / h)**2).sum(1) / (h * np.sqrt(2 * np.pi)) + 1) / (len(p) + 1); l, q = D(g), D(b)
    fig, (a, c) = plt.subplots(2, 1, figsize=(7.8, 4.6), sharex=True, gridspec_kw=dict(height_ratios=[2, 1], hspace=.1)); a.plot(z, l, color=ORANGE, lw=2.3); a.plot(z, q, color=BLUE, lw=2.3); a.plot(g, 0 * g - .25, "|", color=ORANGE, ms=13, mew=2.2); a.plot(b, 0 * b - .6, "|", color=BLUE, ms=13, mew=2); i = l.argmax(); a.text(z[i] - .11, l[i] * .93, "good trials", ha="right"); a.text(.16, q[70] + .45, "other trials"); a.set_yticks([]); a.set_ylabel("density"); a.set_ylim(-.95, l.max() * 1.1)
    c.fill_between(z, l / q, color=AQUA, alpha=.25, lw=0); c.plot(z, l / q, color=AQUA, lw=2); c.set_ylabel("ratio"); c.set_xlabel("setting"); c.set_xlim(0, 1); c.set_yticks([]); return fig


@figure
def successive_halving():
    r = np.random.default_rng(2); t = np.arange(1, 82); C = []
    for _ in range(27): a, b, c = r.uniform(.15, .5), r.uniform(.4, .7), r.uniform(4, 20); C.append(a + b * np.exp(-t / c) + .006 * r.normal(size=81))
    C = np.array(C); ids = np.arange(27); fig, ax = plt.subplots(figsize=(8, 3.9)); prev = 1
    for b in (3, 9, 27, 81):
        keep = ids[C[ids, b - 1].argsort()[:max(1, len(ids) // 3)]] if b < 81 else ids
        for i in ids: ax.plot(t[prev - 1:b], C[i, prev - 1:b], color=ORANGE if b == 81 else BLUE, lw=2.4 if b == 81 else 1.3, alpha=1 if b >= 27 else .6)
        if b < 81: ax.axvline(b, color=MUTED, lw=1, ls=":")
        ax.text(np.sqrt(prev * b), 1.19, f"{len(ids)} trial" + "s" * (len(ids) > 1), ha="center"); ids, prev = keep, b
    ax.set_xscale("log"); ax.set_xticks([1, 3, 9, 27, 81], ["1", "3", "9", "27", "81"]); ax.minorticks_off(); ax.set_ylim(0, 1.27); ax.set_xlim(1, 84); ax.set_xlabel("budget (epochs, logarithmic scale)"); ax.set_ylabel("error"); return fig


@figure
def pareto_weights():
    fig, ax = plt.subplots(1, 2, figsize=(8.2, 3.9)); t = np.linspace(0, 1, 200)
    for a, g, ti in ((ax[0], lambda u: (1 - u)**2, "bent towards the origin"), (ax[1], lambda u: 1 - u**2, "bent outwards")):
        a.plot(t, g(t), color=BLUE, lw=2.4); a.set_title(ti); a.set_xlim(-.05, 1.15); a.set_ylim(-.05, 1.15); a.set_xticks([]); a.set_yticks([]); a.set_xlabel("objective 1"); a.set_ylabel("objective 2")
        for w in (.3, .5, .65, .8): k = (w * t + (1 - w) * g(t)).argmin(); x0, y0 = t[k], g(t[k]); s = -w / (1 - w); xs = np.array([x0 - .22, x0 + .22]); a.plot(xs, y0 + s * (xs - x0), color=MUTED, lw=.9); a.plot(x0, y0, "o", color=ORANGE, ms=8, zorder=5)
    return fig


@figure
def importance_related():
    from sklearn.ensemble import RandomForestRegressor
    r = np.random.default_rng(0); nm = ["size", "rooms", "age", "noise 1", "noise 2"]
    def data(n): s = r.normal(100, 30, n); q = s / 25 + r.normal(0, .5, n); a = r.uniform(0, 80, n); return np.column_stack([s, q, a, r.normal(size=n), r.normal(size=n)]), 3 * s - 1.5 * a + r.normal(0, 30, n)
    (A, ya), (B, yb) = data(1500), data(1500); fit = lambda c: RandomForestRegressor(100, min_samples_leaf=3, max_features=2, random_state=0, n_jobs=3).fit(A[:, c], ya); e = lambda m, X: np.sqrt(np.mean((m.predict(X) - yb)**2)); m = fit(list(range(5))); b = e(m, B); P, D = [], []
    for j in range(5):
        v = []
        for k in range(4): Z = B.copy(); Z[:, j] = np.random.default_rng(k).permutation(Z[:, j]); v.append(e(m, Z) - b)
        c = [k for k in range(5) if k != j]; P.append(np.mean(v)); D.append(e(fit(c), B[:, c]) - b)
    fig, ax = plt.subplots(figsize=(7.6, 3.6)); y = np.arange(5)[::-1]; ax.barh(y + .19, P, .34, color=BLUE); ax.barh(y - .19, np.maximum(D, 0), .34, color=ORANGE); ax.set_yticks(y, nm); ax.grid(axis="y", visible=False); ax.text(P[0] + 1, y[0] + .19, "permutation in the trained model", va="center"); ax.text(max(D[0], 0) + 1, y[0] - .19, "training without the feature", va="center"); ax.set_xlim(0, P[0] * 1.55); ax.set_xlabel("increase of the error"); return fig


@figure
def ice_curves():
    from sklearn.ensemble import HistGradientBoostingRegressor
    r = np.random.default_rng(0); n = 4000; d, k = r.uniform(0, 10, n), r.integers(0, 2, n); y = np.where(k == 1, -2, 2) * (d - 5) + r.normal(0, 3, n); u = r.normal(size=n); X = np.column_stack([d, k, u]); m = HistGradientBoostingRegressor(max_iter=120, learning_rate=.08, random_state=0).fit(X, y + 2 * u); g = np.linspace(.3, 9.7, 40); Z = np.repeat(X[:400, None], 40, 1); Z[:, :, 0] = g; C = m.predict(Z.reshape(-1, 3)).reshape(400, -1)
    fig, ax = plt.subplots(figsize=(7.2, 3.9)); [ax.plot(g, C[i], color=BLUE if k[i] == 0 else AQUA, lw=.9, alpha=.55) for i in range(40)]; ax.plot(g, C.mean(0), color=ORANGE, lw=3.2); ax.set_xlim(0, 12.3); ax.set_xticks(range(0, 11, 2)); ax.text(9.9, C[k[:400] == 0][:, -1].mean(), "patients of type 0", va="center"); ax.text(9.9, C[k[:400] == 1][:, -1].mean(), "patients of type 1", va="center"); ax.text(9.9, C.mean(0)[-1], "mean", va="center"); ax.set_xlabel("dose"); ax.set_ylabel("predicted effect"); return fig


@figure
def ale_vs_pd():
    from sklearn.ensemble import RandomForestRegressor
    r = np.random.default_rng(0); n = 3000; a = r.uniform(0, 1, n); b = a + r.normal(0, .05, n); f = lambda X: X[:, 0]**2 + X[:, 1] + 8 * np.maximum(np.abs(X[:, 0] - X[:, 1]) - .2, 0) * np.sign(X[:, 0] - X[:, 1]); X = np.column_stack([a, b]); g = np.linspace(.02, .98, 40)
    pd = np.array([f(np.column_stack([np.full(n, v), b])).mean() for v in g]); z = np.quantile(a, np.linspace(0, 1, 41)); k = np.clip(np.searchsorted(z, a) - 1, 0, 39); s = np.bincount(k, f(np.column_stack([z[k + 1], b])) - f(np.column_stack([z[k], b])), 40) / np.bincount(k, minlength=40); A = np.r_[0, s.cumsum()]; c = lambda v: v - v.mean()
    fig, (p, q) = plt.subplots(1, 2, figsize=(8.6, 3.8)); i = r.choice(n, 250, replace=False); p.scatter(a[i], b[i], s=11, color=BLUE, alpha=.55, lw=0); p.scatter(np.full(60, .25), b[i[:60]], s=13, color=ORANGE, lw=0, zorder=4); p.set_xlabel("$x_1$"); p.set_ylabel("$x_2$"); p.text(.29, .97, "evaluated for $x_1 = 0.25$", va="center"); p.text(.62, .33, "data")
    q.plot(g, c(pd), color=ORANGE, lw=2.3); q.plot(z, c(A), color=BLUE, lw=2.3); q.plot(g, c(g**2), color=INK, lw=1.3, ls="--"); q.text(.68, 1.9, "partial\ndependence", ha="right", va="center"); q.text(.5, -.75, "ALE and truth"); q.set_xlabel("$x_1$"); q.set_ylabel("effect of $x_1$"); return fig


@figure
def shapley_waterfall():
    from itertools import permutations
    from sklearn.ensemble import RandomForestRegressor
    r = np.random.default_rng(0); n = 2000; X = np.column_stack([r.uniform(40, 160, n), r.uniform(0, 80, n), r.integers(0, 2, n), r.normal(size=n)]); y = 3 * X[:, 0] - X[:, 1] + X[:, 2] * (20 + .5 * X[:, 0]) + r.normal(0, 10, n); m = RandomForestRegressor(100, min_samples_leaf=3, random_state=0, n_jobs=3).fit(X, y); x = np.array([150, 10, 1, .3]); B = X[:100]; C = {}
    def v(S):
        if S not in C: Z = B.copy(); Z[:, list(S)] = x[list(S)]; C[S] = m.predict(Z).mean()
        return C[S]
    phi = np.zeros(4); P = list(permutations(range(4)))
    for o in P:
        for i, j in enumerate(o): phi[j] += (v(frozenset(o[:i + 1])) - v(frozenset(o[:i]))) / len(P)
    fig, ax = plt.subplots(figsize=(7.6, 3.2)); s = v(frozenset()); ax.axvline(s, color=MUTED, lw=1, ls=":"); base = s; lab = ["size = 150", "age = 10", "garden = yes", "noise = 0.3"]
    for k, j in enumerate(np.argsort(-abs(phi))): ax.barh(3 - k, phi[j], left=s, height=.56, color=BLUE if phi[j] > 0 else ORANGE); ax.text(max(s, s + phi[j]) + 3, 3 - k, f"{phi[j]:+.1f}", va="center"); ax.plot([s + phi[j]] * 2, [3 - k - .28, 3 - k - .72], color=MUTED, lw=.9); s += phi[j]; lab[j] = (3 - k, lab[j])
    ax.set_yticks([l[0] for l in lab], [l[1] for l in lab]); ax.grid(axis="y", visible=False); ax.text(base + 3, -.62, f"mean prediction {base:.0f}", va="center", color=MUTED); ax.text(s + 3, -.62, f"prediction {s:.0f}", va="center"); ax.set_ylim(-.85, 3.5); ax.set_xlim(base - 85, s + 75); ax.set_xlabel("predicted price"); return fig


@figure
def shap_summary():
    import shap
    from matplotlib.colors import LinearSegmentedColormap
    from sklearn.ensemble import HistGradientBoostingRegressor
    r = np.random.default_rng(0); n = 3000; nm = ["size", "age", "garden", "distance", "noise"]; X = np.column_stack([r.uniform(40, 160, n), r.uniform(0, 80, n), r.integers(0, 2, n), r.exponential(5, n), r.normal(size=n)]); y = 2 * X[:, 0] - X[:, 1] + X[:, 2] * (1.5 * X[:, 0] - 120) - 40 * np.log1p(X[:, 3]) + r.normal(0, 12, n); m = HistGradientBoostingRegressor(max_iter=150, learning_rate=.08, random_state=0).fit(X[:2000], y[:2000]); T = X[2000:2400]; V = shap.TreeExplainer(m, data=X[:100])(T, check_additivity=False).values; cm = LinearSegmentedColormap.from_list("a", ["#a9c8f2", "#257de0", "#0c2f5e"])
    fig, (a, b) = plt.subplots(1, 2, figsize=(9.2, 3.9), gridspec_kw=dict(width_ratios=[1.25, 1]))
    for k, j in enumerate(np.argsort(-np.abs(V).mean(0))): h, e = np.histogram(V[:, j], 40); c = h[np.clip(np.digitize(V[:, j], e) - 1, 0, 39)] / h.max(); s = a.scatter(V[:, j], 4 - k + r.uniform(-.36, .36, 400) * np.sqrt(c), c=T[:, j].argsort().argsort(), cmap=cm, s=9, lw=0); a.text(-262, 4 - k, nm[j], ha="right", va="center")
    a.set_yticks([]); a.axvline(0, color=MUTED, lw=1); a.set_xlim(-255, 255); a.set_xlabel("contribution to the predicted price"); cb = fig.colorbar(s, ax=a, pad=.02, aspect=30); cb.set_ticks([0, 399], labels=["low", "high"]); cb.outline.set_visible(False); cb.set_label("value of the feature", labelpad=-18)
    for g, c in ((0, BLUE), (1, ORANGE)): b.scatter(T[T[:, 2] == g, 0], V[T[:, 2] == g, 0], s=11, color=c, lw=0, alpha=.75)
    b.text(118, 125, "with a garden", ha="right"); b.text(122, 12, "without", ha="left"); b.set_xlabel("size"); b.set_ylabel("contribution of the size"); return fig


@figure
def lime_widths():
    f = lambda x: np.sin(2.4 * x) - .55 * x + .15 * x**2; x0 = .25; x = np.linspace(-3, 3.4, 300); r = np.random.default_rng(0); fig, axes = plt.subplots(1, 2, figsize=(8.6, 3.5), sharey=True)
    for ax, h, t in zip(axes, (.2, 1.7), ("narrow neighbourhood", "wide neighbourhood")):
        z = np.linspace(-3, 3.4, 2000); w = np.exp(-(z - x0)**2 / (2 * h**2)); b = np.polyfit(z - x0, f(z), 1, w=np.sqrt(w)); ax.fill_between(z, -3.4, -3.4 + 1.3 * w, color=AQUA, alpha=.3, lw=0); ax.plot(x, f(x), color=BLUE, lw=2.1); d = .75 if h < 1 else 2.2; q = np.array([x0 - d, x0 + d]); ax.plot(q, np.polyval(b, q - x0), color=ORANGE, lw=2.8); ax.plot(x0, f(x0), "o", color=INK, ms=7, zorder=5); ax.set_title(t); ax.set_xlabel("feature"); ax.set_ylim(-3.4, 2.8); ax.set_yticks([])
    axes[0].set_ylabel("prediction"); axes[0].text(.6, -3.1, "weights"); axes[1].text(2.25, -3.1, "weights"); axes[0].text(1.05, 1.5, "surrogate"); return fig


@figure
def counterfactual_paths():
    r = np.random.default_rng(2); n = 260; inc, debt = r.lognormal(1.1, .35, n), r.exponential(3, n); g = lambda i, d: 1.1 * i - .7 * d - .7; ok = g(inc, debt) + .0 * r.normal(size=n) > 0; fig, ax = plt.subplots(figsize=(7, 4.3)); ax.scatter(inc[ok], debt[ok], s=15, color=BLUE, alpha=.6, lw=0); ax.scatter(inc[~ok], debt[~ok], s=15, color="#9aa5b1", alpha=.75, lw=0); x = np.linspace(0, 8, 10); ax.plot(x, (1.1 * x - .7) / .7, color=INK, lw=1.6); p = np.array([2.6, 6.4]); ax.set_xlim(0, 7); ax.set_ylim(0, 10)
    for q in ((2.6, (1.1 * 2.6 - .7) / .7 - .15), ((.7 * 6.4 + .7) / 1.1 + .1, 6.4), (3.65, (1.1 * 3.65 - .7) / .7 - .15)): ax.annotate("", q, p, arrowprops=dict(arrowstyle="-|>", color=ORANGE, lw=2.2, shrinkA=5, shrinkB=0))
    ax.plot(*p, "o", color=ORANGE, ms=10, zorder=5); ax.text(2.5, 6.75, "applicant", ha="right"); ax.text(5.9, 2.4, "granted", ha="center"); ax.text(1.0, 8.6, "refused", ha="center"); ax.set_xlabel("income in thousand euros"); ax.set_ylabel("debts in thousand euros"); return fig


@figure
def slice_search():
    import pandas as pd
    from itertools import combinations
    from sklearn.ensemble import HistGradientBoostingClassifier
    r = np.random.default_rng(0); n = 12000; df = pd.DataFrame({"region": r.choice(["north", "south", "east", "west"], n), "device": r.choice(["phone", "tablet", "desktop"], n, p=[.5, .2, .3]), "age": r.integers(18, 80, n), "visits": r.poisson(4, n)}); z = 1.2 * (df.visits - 4) / 2 + .03 * (df.age - 45) + .5 * (df.device == "desktop"); w = (df.region == "north") & (df.device == "tablet"); y = (r.random(n) < 1 / (1 + np.exp(-np.where(w, -.6 * z, 2.2 * z)))).astype(int); X = df.assign(device=df.device.astype("category").cat.codes).drop(columns="region"); m = HistGradientBoostingClassifier(max_iter=30, max_leaf_nodes=6, random_state=0).fit(X[:5000], y[:5000]); V = df[5000:].assign(age=pd.cut(df[5000:].age, [17, 30, 45, 60, 80]).astype(str), visits=pd.cut(df[5000:].visits, [-1, 2, 4, 6, 99]).astype(str)); e = pd.Series((m.predict(X[5000:]) != y[5000:]).astype(float), index=V.index); P = []
    for c in [(k,) for k in V] + list(combinations(V, 2)):
        for k, g in e.groupby([V[q] for q in c]): P.append((len(g), g.mean(), set(k) == {"north", "tablet"}))
    P = np.array(P, float); fig, ax = plt.subplots(figsize=(7.6, 3.9)); q = P[:, 2] == 1; ax.plot(P[~q, 0], 100 * P[~q, 1], "o", color=BLUE, ms=6, alpha=.65, mew=0); ax.plot(P[q, 0], 100 * P[q, 1], "o", color=ORANGE, ms=10); s = np.geomspace(60, 4500, 100); t = e.mean(); ax.plot(s, 100 * (t + 1.645 * np.sqrt(t * (1 - t) / s)), color=MUTED, lw=1.2, ls="--"); ax.axhline(100 * t, color=MUTED, lw=1, ls=":"); ax.set_xscale("log"); ax.set_xticks([100, 300, 1000, 3000], ["100", "300", "1,000", "3,000"]); ax.minorticks_off(); ax.text(P[q, 0][0] * 1.1, 100 * P[q, 1][0], "north and tablet", va="center"); ax.text(56, 100 * t - 1.3, "mean error", va="top", color=MUTED); ax.set_ylim(0, 70); ax.set_xlabel("number of cases in the slice"); ax.set_ylabel("error in %"); return fig


@figure
def label_suspicion():
    from sklearn.linear_model import LogisticRegression
    from sklearn.model_selection import cross_val_predict
    r = np.random.default_rng(0); X = r.normal(size=(3000, 10)); t = (X[:, 0] + .8 * X[:, 1] - .6 * X[:, 2] + .3 * r.normal(size=3000) > 0).astype(int); g = np.where(r.random(3000) < .06, 1 - t, t); p = cross_val_predict(LogisticRegression(), X, g, cv=5, method="predict_proba")[np.arange(3000), g]; b = np.linspace(0, 1, 26); fig, ax = plt.subplots(figsize=(7.4, 3.5)); ax.hist([p[g != t], p[g == t]], b, stacked=True, color=[ORANGE, BLUE], rwidth=.92); ax.set_ylim(0, 110); ax.set_xlim(0, 1); ax.text(.05, 48, "wrong labels"); ax.text(.47, 88, "correct labels\n(bars cut off at 110)", ha="right", va="center"); ax.set_xlabel("out-of-fold probability of the given label"); ax.set_ylabel("cases"); return fig


@figure
def fairness_identity():
    b = np.linspace(.02, .6, 200); fig, ax = plt.subplots(figsize=(7.2, 3.7))
    for r, c in ((.4, AQUA), (.6, BLUE), (.8, ORANGE)): v = b / (1 - b) * .3 / .7 * r; ax.plot(b, v, color=c, lw=2.3); ax.text(.607, v[-1], f"recall {r:.0%}", va="center")
    for q in (.2, .4): v = q / (1 - q) * .3 / .7 * .6; ax.plot([q, q, 0], [0, v, v], color=MUTED, lw=1, ls=":"); ax.plot(q, v, "o", color=INK, ms=6)
    ax.text(.205, .02, "group B"); ax.text(.405, .02, "group A"); ax.set_xlim(0, .71); ax.set_ylim(0, .55); ax.set_xticks([0, .2, .4, .6], ["0", "20%", "40%", "60%"]); ax.set_yticks([0, .1, .2, .3, .4, .5], ["0", "10%", "20%", "30%", "40%", "50%"]); ax.set_xlabel("base rate"); ax.set_ylabel("false positive rate"); return fig


@figure
def experiment_record():
    fig, ax = plt.subplots(figsize=(8.6, 3.8)); ax.axis("off"); ax.set_xlim(0, 10); ax.set_ylim(0, 5.4); ins = [("code", "commit, open changes"), ("data", "hash, origin, division"), ("settings", "all, with defaults"), ("random numbers", "seeds"), ("software", "versions")]; outs = [("measures", "all, per fold"), ("predictions", "validation cases"), ("files", "model, plots"), ("time and status", "also failures")]
    box = lambda x, y, w, h, c, lw=1.4: ax.add_patch(plt.Rectangle((x, y), w, h, facecolor="white", edgecolor=c, lw=lw))
    for k, (a, b) in enumerate(ins): y = 4.45 - k * 1.03; box(0, y, 3.1, .82, BLUE); ax.text(.13, y + .55, a, va="center"); ax.text(.13, y + .22, b, va="center", fontsize=8.5, color=MUTED); ax.annotate("", (3.95, 2.75), (3.1, y + .41), arrowprops=dict(arrowstyle="-", color=MUTED, lw=1))
    box(3.95, 2.05, 2.1, 1.4, INK, 1.7); ax.text(5, 3.02, "experiment", ha="center", va="center"); ax.text(5, 2.5, "identifier = hash\nof the inputs", ha="center", va="center", fontsize=8.5, color=MUTED)
    for k, (a, b) in enumerate(outs): y = 3.95 - k * 1.03; box(6.9, y, 3.1, .82, ORANGE); ax.text(7.03, y + .55, a, va="center"); ax.text(7.03, y + .22, b, va="center", fontsize=8.5, color=MUTED); ax.annotate("", (6.9, y + .41), (6.05, 2.75), arrowprops=dict(arrowstyle="-", color=MUTED, lw=1))
    return fig


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name in sys.argv[1:] or FIGS:
        fig = FIGS[name](); fig.tight_layout(); fig.savefig(OUT / f"{name}.png", dpi=160, facecolor="white"); plt.close(fig); print(name)
