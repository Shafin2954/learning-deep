#!/usr/bin/env python3
"""Draw the explanatory figures of the Time Series & Forecasting course.

    python tools/figures/time_series_forecasting.py            # all figures
    python tools/figures/time_series_forecasting.py patterns # only these

Files go to web/public/figures/time-series-forecasting/<name>.png. Names describe the picture, not the
chapter number, so renumbering a course never breaks a link.
"""
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "web/public/figures/time-series-forecasting"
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


def _data():
    import pandas as pd, statsmodels.api as sm
    from statsmodels.datasets import co2, elec_equip, sunspots
    return (co2.load_pandas().data["co2"].resample("MS").mean().interpolate(), elec_equip.load_pandas().data.iloc[:, 0], sunspots.load_pandas().data.set_index("YEAR")["SUNACTIVITY"],
            pd.read_csv(Path(sm.__file__).parent / "tsa/stl/tests/results/mstl_elec_vic.csv", index_col="ds", parse_dates=True)["y"] / 1000)


def _acf(y, n):
    d = np.asarray(y, float) - np.mean(y); return np.array([np.sum(d[k:] * d[:len(d) - k]) / np.sum(d**2) for k in range(n + 1)])


@figure
def patterns():
    c, e, s, v = _data(); v = v["2012-03-05":"2012-04-01"]; fig, axes = plt.subplots(2, 2, figsize=(9.4, 5.4))
    for ax, y, t, u in zip(axes.flat, (c, e, s, v), ("carbon dioxide", "turnover, electrical equipment", "sunspots per year", "electricity demand, four weeks"), ("ppm", "index", "number", "GW")):
        ax.plot(y.index, y, color=BLUE, lw=1.3); ax.set_title(t); ax.set_ylabel(u)
    import matplotlib.dates as md
    axes[1, 1].xaxis.set_major_locator(md.DayLocator(interval=7)); axes[1, 1].xaxis.set_major_formatter(md.DateFormatter("%d %b"))
    return fig


@figure
def seasonal_plots():
    _, e, _, v = _data(); fig, (a, b) = plt.subplots(1, 2, figsize=(9.4, 3.9))
    for y in range(1996, 2012):
        s = e[str(y)]; hi = y == 2009; a.plot(range(1, 13), s, color=ORANGE if hi else "#a9c8f0", lw=2.4 if hi else 1.2, zorder=3 if hi else 2)
        if y in (1996, 2007, 2009): a.text(12.2, s.iloc[-1], str(y), va="center", fontsize=10)
    a.set_xticks(range(1, 13)); a.set_xlim(1, 13.6); a.set_xlabel("month"); a.set_ylabel("turnover index")
    d = v["2012-01-30":"2012-05-27"]; w = d.groupby([d.index.dayofweek >= 5, d.index.hour]).mean()
    b.plot(w[False], color=BLUE, lw=2.2); b.plot(w[True], color=ORANGE, lw=2.2); label(b, (10.5, w[False][14] + .12), "Monday to Friday"); label(b, (12, w[True][12] - .22), "weekend")
    b.set_xticks(range(0, 25, 4)); b.set_xlabel("hour"); b.set_ylabel("mean demand (GW)")
    return fig


@figure
def lag_plots():
    _, e, _, _ = _data(); t = np.arange(len(e)); f = (e - np.polyval(np.polyfit(t, e, 3), t)).to_numpy(); fig, axes = plt.subplots(1, 3, figsize=(9.4, 3.3), sharey=True)
    for ax, k in zip(axes, (1, 6, 12)):
        ax.scatter(f[:-k], f[k:], color=BLUE, s=14, alpha=.6); ax.set_title(f"lag {k}: r = {_acf(f, k)[k]:.2f}"); ax.set_xlabel(f"value {k} month{'s' * (k > 1)} before")
    axes[0].set_ylabel("value")
    return fig


@figure
def correlograms():
    c, _, s, _ = _data(); t = np.arange(len(c)); fig, axes = plt.subplots(2, 2, figsize=(9.4, 5.2), sharey=True)
    for ax, y, n, h in zip(axes.flat, (c, c - np.polyval(np.polyfit(t, c, 3), t), s, np.random.default_rng(1).normal(size=300)), (48, 48, 48, 48), ("carbon dioxide", "carbon dioxide without trend", "sunspots", "random numbers")):
        r = _acf(y, n); ax.axhspan(-1.96 / np.sqrt(len(y)), 1.96 / np.sqrt(len(y)), color="#dddddd", zorder=1); ax.bar(range(1, n + 1), r[1:], color=BLUE, width=.6, zorder=2); ax.set_title(h); ax.set_xticks(range(0, 49, 12)); ax.axhline(0, color="#999999", lw=1)
    for ax in axes[1]: ax.set_xlabel("lag")
    for ax in axes[:, 0]: ax.set_ylabel("autocorrelation")
    return fig


@figure
def stationary_or_not():
    r = np.random.default_rng(6); T = 300; e = r.normal(size=(5, T)); a = np.zeros(T); t = np.arange(T)
    for i in range(1, T): a[i] = .8 * a[i - 1] + e[1, i]
    fig = plt.figure(figsize=(9.4, 5)); g = fig.add_gridspec(2, 6)
    for k, (y, n, pos) in enumerate(((e[0], "white noise", g[0, :3]), (a, "a series with memory", g[0, 3:]), (.03 * t + e[2], "trend", g[1, :2]), (e[3] * (.3 + t / 100), "growing scatter", g[1, 2:4]), (e[4].cumsum(), "random walk", g[1, 4:]))):
        ax = fig.add_subplot(pos); ax.plot(t, y, color=BLUE if k < 2 else ORANGE, lw=1.1); ax.set_title(n)
    return fig


@figure
def differences():
    _, e, _, _ = _data(); fig, axes = plt.subplots(2, 2, figsize=(9.4, 5), sharex=True)
    for ax, y, n in zip(axes.flat, (e, e.diff(), e.diff(12), e.diff(12).diff()), ("level", "first difference", "seasonal difference", "both")): ax.plot(y, color=BLUE, lw=1.3); ax.set_title(n)
    return fig


@figure
def log_scale():
    r = np.random.default_rng(0); t = np.arange(144); y = np.exp(4 + .015 * t + .17 * np.sin(2 * np.pi * t / 12) + r.normal(0, .03, 144)); fig, (a, b) = plt.subplots(1, 2, figsize=(9.2, 3.2))
    a.plot(t, y, color=BLUE, lw=1.6); a.set_title("original values"); b.plot(t, np.log(y), color=BLUE, lw=1.6); b.set_title("logarithm")
    for x in (a, b): x.set_xlabel("month")
    return fig


def _ma(y, m):
    w = np.r_[.5, np.ones(m - 1), .5] / m if m % 2 == 0 else np.ones(m) / m; k = len(w) // 2; o = np.full(len(y), np.nan); o[k:len(y) - k] = np.convolve(y, w, mode="valid"); return o


@figure
def moving_averages():
    e = _data()[1]; v = e.to_numpy(); fig, ax = plt.subplots(figsize=(8.8, 3.7)); ax.plot(e.index, v, color="#c9cfd6", lw=1.1); ax.plot(e.index, _ma(v, 5), color=ORANGE, lw=1.5); ax.plot(e.index, _ma(v, 12), color=BLUE, lw=2.6)
    import pandas as pd
    for d, y, s, c in (("2009-09", 130, "5 months", ORANGE), ("2009-09", 123.5, "2 × 12 months", BLUE), ("2009-09", 136.5, "original", "#9aa5b1")): ax.plot([pd.Timestamp(d), pd.Timestamp("2010-07")], [y, y], color=c, lw=2.5); ax.text(pd.Timestamp("2010-10"), y, s, va="center")
    ax.set_ylabel("turnover index"); return fig


def _panels(series, names, bar, size=(8.8, 6), fmt=None, h=None):
    fig, axes = plt.subplots(len(series), 1, figsize=size, sharex=True)
    for ax, s, n in zip(axes, series, names):
        ax.plot(s.index, s, color=BLUE, lw=1.3); ax.set_ylabel(n); lo, hi = ax.get_ylim(); c = (lo + hi) / 2; ax.set_ylim(min(lo, c - bar * .55), max(hi, c + bar * .55)); x = 1.012
        ax.plot([x, x], [c - bar / 2, c + bar / 2], color="#8a949e", lw=5, transform=ax.get_yaxis_transform(), clip_on=False, solid_capstyle="butt")
    return fig, axes


@figure
def classical_decomposition():
    from statsmodels.tsa.seasonal import seasonal_decompose
    e = _data()[1]; d = seasonal_decompose(e, period=12); return _panels((e, d.trend, d.seasonal, d.resid), ("series", "trend", "season", "remainder"), 10)[0]


@figure
def stl_decomposition():
    from statsmodels.tsa.seasonal import STL
    e = _data()[1]; d = STL(e, period=12, seasonal=7).fit(); return _panels((e, d.trend, d.seasonal, d.resid), ("series", "trend", "season", "remainder"), 10)[0]


@figure
def mstl_demand():
    import matplotlib.dates as md
    from statsmodels.tsa.seasonal import MSTL
    v = _data()[3]; d = MSTL(v, periods=(24, 168)).fit(); c = lambda s: s["2012-03-05":"2012-04-01"]
    fig, axes = _panels([c(s) for s in (v, d.trend, d.seasonal["seasonal_24"], d.seasonal["seasonal_168"], d.resid)], ("demand", "trend", "day", "week", "remainder"), 2, (8.8, 7)); axes[-1].xaxis.set_major_locator(md.DayLocator(interval=7)); axes[-1].xaxis.set_major_formatter(md.DateFormatter("%d %b")); return fig


@figure
def baseline_forecasts():
    e = _data()[1]; a, b = e[:-24], e[-24:]; fig, ax = plt.subplots(figsize=(8.8, 3.8)); ax.plot(e.index[-84:], e[-84:], color="#9aa5b1", lw=1.3); h = np.arange(1, 25); x = b.index
    for f, c, n, y in ((np.full(24, a.mean()), INK, "mean", 101.5), (np.full(24, a.iloc[-1]), AQUA, "naive", 92), (np.resize(a[-12:], 24), BLUE, "seasonal naive", 114), (a.iloc[-1] + h * (a.iloc[-1] - a.iloc[0]) / (len(a) - 1), ORANGE, "drift", 97)):
        ax.plot(x, f, color=c, lw=2); ax.text(x[-1] + (x[-1] - x[-2]) * 1.2, f[-1] - {"naive": 3.2, "seasonal naive": .4}.get(n, 0) + (1 if n == "drift" else 0), n, va="center")
    ax.set_xlim(x[0] - (x[-1] - x[0]) * 2.6, x[-1] + (x[-1] - x[0]) * .5); ax.set_ylabel("turnover index"); return fig


@figure
def mape_mase():
    c, e, s, _ = _data(); names = ["turnover", "carbon dioxide", "sunspots"]; P, M = [], []
    for y, m in ((e.to_numpy(), 12), (c.to_numpy(), 12), (s.to_numpy(), 11)):
        a, b = y[:-24], y[-24:]; r = np.abs(b - np.resize(a[-m:], 24)); P.append(100 * np.mean(r / b)); M.append(r.mean() / np.abs(a[m:] - a[:-m]).mean())
    fig, (x, z) = plt.subplots(1, 2, figsize=(9, 2.6), sharey=True)
    for ax, v, t, f in ((x, P, "MAPE in percent", "{:.1f}"), (z, M, "MASE", "{:.2f}")):
        ax.barh(names, v, color=BLUE, height=.55); ax.set_title(t); ax.grid(axis="y", visible=False); ax.set_xlim(0, max(v) * 1.16)
        for i, q in enumerate(v): ax.text(q + max(v) * .015, i, f.format(q), va="center")
    x.invert_yaxis(); return fig


@figure
def rolling_origin():
    fig, axes = plt.subplots(2, 1, figsize=(8.8, 4.6), sharex=True)
    for ax, slide, t in zip(axes, (False, True), ("growing window", "sliding window")):
        for i in range(6):
            o = 24 + 6 * i; a = o - 24 if slide else 0; ax.barh(i, o - a - .3, left=a, color=BLUE, height=.6); ax.barh(i, 6 - .3, left=o, color=ORANGE, height=.6)
        ax.invert_yaxis(); ax.set_yticks(range(6), [f"origin {i + 1}" for i in range(6)]); ax.grid(axis="y", visible=False); ax.set_title(t, loc="left")
    axes[1].set_xlabel("month"); axes[0].text(12, 0, "training", color="white", ha="center", va="center"); axes[0].text(33, 0, "forecast horizon", va="center"); return fig


@figure
def smoothing_weights():
    fig, axes = plt.subplots(1, 3, figsize=(9.2, 2.9), sharey=True); k = np.arange(20)
    for ax, a in zip(axes, (.1, .3, .7)): ax.bar(k, a * (1 - a)**k, color=BLUE, width=.7); ax.set_title(f"α = {a}"); ax.set_xlabel("age in steps"); ax.grid(axis="x", visible=False)
    axes[0].set_ylabel("weight"); return fig


@figure
def nile_smoothing():
    from statsmodels.datasets import nile
    d = nile.load_pandas().data; x, y = d["year"].to_numpy(), d["volume"].to_numpy(); fig, ax = plt.subplots(figsize=(8.8, 3.6)); ax.plot(x, y, color="#b4bcc5", lw=1.2, marker="o", ms=3)
    for a, c, t in ((.05, ORANGE, "α = 0.05"), (.25, BLUE, "α = 0.25")):
        l, f = 1110., []
        for v in y: f.append(l); l += a * (v - l)
        ax.plot(x, f, color=c, lw=2.4); ax.text(1971.5, l, t, va="center")
    ax.set_xlim(1869, 1983); ax.set_ylabel("flow (10⁸ m³ per year)"); return fig


@figure
def damped_trend():
    r = np.random.default_rng(3); t = np.arange(40); y = 50 + 1.5 * t + r.normal(0, 2, 40); l, b = 50 + 1.5 * 39, 1.5; h = np.arange(0, 41); fig, ax = plt.subplots(figsize=(8.4, 3.6)); ax.plot(t, y, color="#9aa5b1", lw=1.3)
    for p, c, s in ((1., ORANGE, "linear"), (.95, AQUA, "φ = 0.95"), (.85, BLUE, "φ = 0.85")):
        f = l + np.r_[0, np.cumsum(p**np.arange(1, 41))] * b; ax.plot(39 + h, f, color=c, lw=2.4); ax.text(80, f[-1], s, va="center")
    ax.set_xlim(0, 90); ax.set_xlabel("time"); ax.set_ylabel("value"); return fig


@figure
def holt_winters():
    from statsmodels.tsa.holtwinters import ExponentialSmoothing
    import warnings; warnings.simplefilter("ignore"); e = _data()[1].asfreq("MS"); a, b = e[:-24], e[-24:]; m = ExponentialSmoothing(a, trend="add", seasonal="add", seasonal_periods=12, initialization_method="estimated").fit()
    fig, axes = plt.subplots(3, 1, figsize=(8.8, 5.8), sharex=True, gridspec_kw=dict(height_ratios=[2, 1, 1])); ax = axes[0]; ax.plot(e.index, e, color="#9aa5b1", lw=1.2); ax.plot(b.index, m.forecast(24), color=ORANGE, lw=2); ax.axvline(a.index[-1], color=MUTED, lw=1, ls=":")
    label(ax, (b.index[3], 128), "forecast"); ax.set_ylabel("turnover"); axes[1].plot(a.index, m.level, color=BLUE, lw=1.6); axes[1].set_ylabel("level"); axes[2].plot(a.index, m.season, color=BLUE, lw=1.2); axes[2].set_ylabel("season"); return fig


@figure
def kalman_nile():
    from statsmodels.datasets import nile
    d = nile.load_pandas().data; x, y = d["year"].to_numpy(), d["volume"].to_numpy(float); z = np.r_[y, np.full(20, np.nan)]; z[20:40] = z[60:80] = np.nan; a, P, q, r = 0., 1e7, 1469., 15099.; A, V = [], []
    for v in z:
        if not np.isnan(v): K = P / (P + r); a += K * (v - a); P *= 1 - K
        A.append(a); V.append(P); P += q
    A, V, t = np.array(A), 1.96 * np.sqrt(V), np.arange(1871, 1991); fig, ax = plt.subplots(figsize=(8.8, 3.8)); ax.fill_between(t, A - V, A + V, color=BLUE, alpha=.16, lw=0); ax.plot(t, A, color=BLUE, lw=2.2)
    k = ~np.isnan(z[:100]); ax.scatter(x[k], y[k], s=13, color=INK, zorder=3); ax.scatter(x[~k], y[~k], s=13, facecolor="white", edgecolor="#9aa5b1", zorder=3)
    for c, s in ((1901, "gap"), (1941, "gap"), (1981, "forecast")): ax.text(c, 1440, s, ha="center", color=MUTED)
    ax.set_ylim(350, 1500); ax.set_ylabel("flow (10⁸ m³ per year)"); return fig


def _arma(ar, ma, n, seed):
    r = np.random.default_rng(seed); e = r.normal(size=n + 200); y = np.zeros(n + 200)
    for t in range(5, n + 200): y[t] = e[t] + sum(c * y[t - 1 - i] for i, c in enumerate(ar)) + sum(c * e[t - 1 - i] for i, c in enumerate(ma))
    return y[200:]


@figure
def ar_examples():
    fig, axes = plt.subplots(2, 3, figsize=(9.4, 4.4))
    for (a, b), c, t in zip(axes.T, ([.8], [-.8], [1.5, -.85]), ("φ₁ = 0.8", "φ₁ = −0.8", "φ₁ = 1.5, φ₂ = −0.85")): y = _arma(c, [], 1000, 1); a.plot(y[:100], color=BLUE, lw=1.3); a.set_title(t); b.bar(range(1, 25), _acf(y, 24)[1:], color=BLUE, width=.6); b.set_ylim(-1, 1); b.axhline(0, color="#999999", lw=1); b.set_xlabel("lag"); b.set_xticks(range(0, 25, 6))
    axes[0, 0].set_ylabel("series"); axes[1, 0].set_ylabel("autocorrelation"); return fig


@figure
def sunspot_forecast():
    s = _data()[2]; y = s.to_numpy(); x = s.index.to_numpy(); a = y[:-22]; fig, ax = plt.subplots(figsize=(8.8, 3.7)); ax.plot(x[-90:], y[-90:], color="#9aa5b1", lw=1.3); h = x[-22:]
    for p, c in ((2, ORANGE), (9, BLUE)):
        X = np.column_stack([np.ones(len(a) - p)] + [a[p - j:len(a) - j] for j in range(1, p + 1)]); b = np.linalg.lstsq(X, a[p:], rcond=None)[0]; s2 = np.mean((a[p:] - X @ b)**2); w, f = [1.], list(a[-p:])
        for j in range(22): f.append(b[0] + sum(b[i] * f[-i] for i in range(1, p + 1))); w.append(sum(b[i + 1] * w[-1 - i] for i in range(min(p, len(w)))))
        f = np.array(f[p:]); sd = 1.96 * np.sqrt(s2 * np.cumsum(np.square(w[:22])))
        if p == 9: ax.fill_between(h, f - sd, f + sd, color=BLUE, alpha=.14, lw=0)
        ax.plot(h, f, color=c, lw=2.2); ax.text(h[-1] + 1, f[-1], f"AR({p})", va="center")
    ax.axvline(x[-22] - .5, color=MUTED, lw=1, ls=":"); ax.set_xlim(x[-90], 2017); ax.set_ylabel("sunspots"); return fig


@figure
def ar_ma_patterns():
    from statsmodels.tsa.stattools import pacf
    fig, axes = plt.subplots(2, 2, figsize=(9, 4.6), sharex=True, sharey=True); n = 1000
    for (a, b), (ar, ma, t) in zip(axes, (([.8], [], "AR(1)"), ([], [.8], "MA(1)"))):
        y = _arma(ar, ma, n, 4)
        for ax, r, k in ((a, _acf(y, 15)[1:], "autocorrelation"), (b, pacf(y, nlags=15)[1:], "partial autocorrelation")): ax.axhspan(-1.96 / n**.5, 1.96 / n**.5, color="#dddddd"); ax.bar(range(1, 16), r, color=BLUE, width=.55); ax.axhline(0, color="#999999", lw=1); ax.set_title(f"{t}: {k}")
    for ax in axes[1]: ax.set_xlabel("lag")
    return fig


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name in sys.argv[1:] or FIGS:
        fig = FIGS[name](); fig.tight_layout(); fig.savefig(OUT / f"{name}.png", dpi=160, facecolor="white"); plt.close(fig); print(name)
