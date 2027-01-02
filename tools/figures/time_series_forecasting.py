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


def _growth():
    from statsmodels.datasets import macrodata
    return 100 * np.log(macrodata.load_pandas().data["realgdp"].to_numpy())


def _bars(ax, r, n, t, limit=True):
    if limit: ax.axhspan(-1.96 / n**.5, 1.96 / n**.5, color="#dddddd", lw=0)
    ax.bar(range(1, len(r) + 1), r, color=BLUE, width=.55); ax.axhline(0, color="#999999", lw=1); ax.set_title(t); ax.set_xlabel("lag")


@figure
def gdp_identification():
    from statsmodels.tsa.stattools import pacf
    g = np.diff(_growth()); fig, ax = plt.subplots(1, 3, figsize=(9.4, 3), gridspec_kw=dict(width_ratios=[1.7, 1, 1])); ax[0].plot(1959.25 + np.arange(len(g)) / 4, g, color=BLUE, lw=1.1); ax[0].set_title("growth in percent per quarter")
    _bars(ax[1], _acf(g, 12)[1:], len(g), "autocorrelation"); _bars(ax[2], pacf(g, nlags=12)[1:], len(g), "partial autocorrelation"); [a.set_ylim(-.3, .45) for a in ax[1:]]; return fig


@figure
def arima_residuals():
    from statsmodels.tsa.arima.model import ARIMA
    from scipy.stats import norm
    r = ARIMA(_growth(), order=(0, 1, 2), trend="t").fit().resid[1:]; fig, ax = plt.subplots(1, 3, figsize=(9.4, 3), gridspec_kw=dict(width_ratios=[1.7, 1, 1])); ax[0].plot(1959.25 + np.arange(len(r)) / 4, r, color=BLUE, lw=1.1); ax[0].set_title("residuals")
    _bars(ax[1], _acf(r, 12)[1:], len(r), "autocorrelation"); ax[1].set_ylim(-.3, .45); ax[2].hist(r, 24, density=True, color="#a9cbf3"); x = np.linspace(-4, 4, 200); ax[2].plot(x, norm.pdf(x, r.mean(), r.std()), color=INK, lw=1.5); ax[2].set_title("distribution"); return fig


@figure
def seasonal_identification():
    y = _data()[1].to_numpy(); s = y[12:] - y[:-12]; fig, axes = plt.subplots(2, 2, figsize=(9.2, 4.6), gridspec_kw=dict(width_ratios=[1.6, 1]), sharex="col")
    for (a, b), z, o, t in zip(axes, (s, np.diff(s)), (1996, 1996 + 1 / 12), ("seasonal difference", "seasonal and first difference")): a.plot(o + np.arange(len(z)) / 12, z, color=BLUE, lw=1.1); a.set_title(t); a.axhline(0, color="#999999", lw=1); _bars(b, _acf(z, 26)[1:], len(z), "autocorrelation"); b.set_xticks((1, 6, 12, 18, 24)); b.set_ylim(-.6, 1)
    axes[0, 1].set_xlabel(""); axes[1, 0].set_xticks(range(1996, 2017, 4)); return fig


@figure
def dynamic_regression():
    import pandas as pd, warnings
    from dateutil.easter import easter
    from statsmodels.tsa.arima.model import ARIMA
    warnings.simplefilter("ignore"); r = np.random.default_rng(5); d = pd.date_range("2023-01-01", "2025-12-31"); n = len(d); p = np.zeros(n)
    for s in range(14, n - 20, 45): p[s:s + 5] = 1
    q = np.zeros(n)
    for y in (2023, 2024, 2025): e = pd.Timestamp(easter(y)); q[(d >= e - pd.Timedelta(days=7)) & (d < e)] = 1
    u = np.zeros(n); z = r.normal(0, 4, n)
    for t in range(1, n): u[t] = .7 * u[t - 1] + z[t]
    y = 100 + np.array([0, -2, -1, 1, 8, 12, -18])[d.dayofweek] + 20 * p + 15 * q + u; W = pd.get_dummies(d.dayofweek, drop_first=True).to_numpy(float); k = int(np.flatnonzero(d == "2025-03-31")[0]); h = slice(k, k + 28); fig, ax = plt.subplots(figsize=(9, 3.9))
    ax.plot(d[k - 42:k + 28], y[k - 42:k + 28], color="#9aa5b1", lw=1.5)
    for X, c, t in ((W, ORANGE, "without the inputs"), (np.column_stack([p, q, W]), BLUE, "with the inputs")): f = ARIMA(y[:k], exog=X[:k], order=(1, 0, 0)).fit().forecast(28, exog=X[h]); ax.plot(d[h], f, color=c, lw=2, label=t)
    for s, t in ((p, "promotion"), (q, "before\nEaster")):
        i = np.flatnonzero(s[h]) + k
        if len(i): ax.axvspan(d[i[0]] - pd.Timedelta(hours=12), d[i[-1]] + pd.Timedelta(hours=12), color="#eeeeee", zorder=0, lw=0); ax.text(d[i[len(i) // 2]], 147, t, ha="center", va="top", color=MUTED)
    ax.axvline(d[k] - pd.Timedelta(hours=12), color=MUTED, lw=1, ls=":"); ax.set_ylim(65, 150); ax.set_ylabel("sales"); ax.legend(loc="upper left", frameon=False); import matplotlib.dates as md; ax.xaxis.set_major_formatter(md.DateFormatter("%d %b")); return fig


@figure
def feature_cutoff():
    y = _data()[3].to_numpy()[24 * 45:24 * 45 + 24 * 9 + 24]; n = len(y) - 24; fig, ax = plt.subplots(figsize=(9, 3.5)); ax.plot(np.arange(n), y[:n], color=BLUE, lw=1.6); ax.plot(np.arange(n, n + 24), y[n:], color="#c3cad2", lw=1.6); ax.axvline(n - .5, color=MUTED, lw=1, ls=":"); g = n + 15; top = y.max()
    ax.scatter([g], [y[g]], s=55, color=ORANGE, zorder=4); ax.annotate("target", (g, y[g]), (g + 12, y[g] + .5), arrowprops=dict(arrowstyle="-", color=MUTED), va="center")
    for k, t in ((24, "lag 24"), (168, "lag 168")): ax.scatter([g - k], [y[g - k]], s=45, color=AQUA, zorder=4); ax.annotate(t, (g - k, y[g - k]), (g - k, top + .75), ha="center", arrowprops=dict(arrowstyle="-", color=MUTED))
    ax.scatter([g - 1], [y[g - 1]], s=45, marker="x", color=INK, zorder=5); ax.annotate("lag 1, unknown", (g - 1, y[g - 1]), (g + 12, y[g] - 1.1), arrowprops=dict(arrowstyle="-", color=MUTED), va="center"); ax.axvspan(n - 24.5, n - .5, color="#e3f6f1", zorder=0, lw=0); ax.text(n - 12, y.min() - .35, "window", ha="center", color=MUTED); ax.text(n + 1, y.min() - .35, "origin", color=MUTED)
    ax.set_ylim(y.min() - .6, top + 1.2); ax.set_xlim(0, n + 75); ax.set_xticks(range(0, n + 25, 24), [f"day {i + 1}" for i in range(n // 24 + 2)]); ax.set_ylabel("demand in GW"); return fig


@figure
def trees_trend():
    import pandas as pd
    from sklearn.ensemble import HistGradientBoostingRegressor
    t = np.arange(400); r = np.random.default_rng(0); s = pd.Series(.3 * t + 8 * np.sin(2 * np.pi * t / 7) + r.normal(0, 2, 400)); g = pd.DataFrame({"a": s.shift(7), "b": s.shift(14), "m": s.shift(7).rolling(7).mean(), "w": t % 7}); ok = g.notna().all(axis=1); a, b = ok & (t < 300), t >= 300
    f1 = HistGradientBoostingRegressor(max_iter=200, random_state=0).fit(g[a], s[a]).predict(g[b]); X = g.assign(a=g.a - g.m, b=g.b - g.m).drop(columns="m"); f2 = HistGradientBoostingRegressor(max_iter=200, random_state=0).fit(X[a], (s - g.m)[a]).predict(X[b]) + g.m[b]
    fig, ax = plt.subplots(figsize=(9, 3.6)); ax.plot(t[200:], s[200:], color="#b4bcc5", lw=1.2); ax.plot(t[b], f1, color=ORANGE, lw=1.6); ax.plot(t[b], f2, color=BLUE, lw=1.6); ax.axvline(299.5, color=MUTED, lw=1, ls=":"); ax.text(402, np.mean(f1[-14:]), "target y", va="center"); ax.text(402, np.mean(f2[-14:]), "target minus\nrecent mean", va="center"); ax.set_xlim(200, 432); ax.set_xlabel("time"); ax.set_ylabel("value"); return fig


@figure
def recursive_direct():
    fig, axes = plt.subplots(2, 1, figsize=(8.8, 4.6))
    for ax, rec in zip(axes, (True, False)):
        ax.axis("off"); ax.set_xlim(-.6, 8.8); ax.set_ylim(-1.55, 1.75); ax.set_title("recursive" if rec else "direct", loc="left")
        for i in range(8):
            k = i < 4; ax.add_patch(plt.Circle((i * 1.1, 0), .36, facecolor="#d3e5fa" if k else "#fde0d2", edgecolor=BLUE if k else ORANGE, lw=1.4)); ax.text(i * 1.1, 0, f"$y_{{{i - 3}}}$" if k else f"$\\hat{{y}}_{{{i - 3}}}$", ha="center", va="center", fontsize=12)
        src = [(i + 3) * 1.1 for i in range(4)] if rec else [3.3] * 4
        for i, a in enumerate(src):
            b = (i + 4) * 1.1; ax.annotate("", (b, .4), (a, .4), arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.2, connectionstyle=f"arc3,rad={-.5 if rec else -.32 - .03 * i}"))
            if not rec: ax.text(b, -.68, f"model {i + 1}", ha="center", color=MUTED)
            else: ax.text((a + b) / 2, .95, "model", ha="center", color=MUTED)
        ax.text(1.65, -.68, "known values", ha="center", color=MUTED)
    axes[0].set_ylim(-.95, 1.75); axes[1].set_ylim(-.95, 1.75); axes[0].set_aspect("equal"); axes[1].set_aspect("equal"); return fig


def _shop():
    r = np.random.default_rng(0); N, T = 200, 117; level = np.exp(r.normal(3, 1, N)); c = r.integers(0, 4, N); up = np.array([.2, .5, .8, 1.2]); ph, sz = r.choice([0, 26], N), r.uniform(0, .4, N); t = np.arange(T); p = r.random((N, T)) < .1; d = r.normal(0, .04, (N, T)).cumsum(axis=1)
    s = r.poisson(level[:, None] * np.exp(sz[:, None] * np.cos(2 * np.pi * (t - ph[:, None]) / 52) + np.log1p(up[c])[:, None] * p + d)).astype(float); return s, p, c, up


@figure
def many_series():
    s = _shop()[0]; o = np.argsort(s.mean(axis=1))[[20, 60, 100, 140, 175, 195]]; fig, (a, b) = plt.subplots(1, 2, figsize=(9.2, 3.3)); C = plt.cm.Blues(np.linspace(.35, .95, 6))
    for i, k in enumerate(o): a.plot(s[k], color=C[i], lw=1.1); m = np.array([s[k, max(0, t - 8):t].mean() if t else np.nan for t in range(117)]); b.plot((s[k] / (m + .5))[8:], color=C[i], lw=.9)
    a.set_title("sales per week"); b.set_title("sales divided by the mean of 8 weeks"); [x.set_xlabel("week") for x in (a, b)]; return fig


@figure
def local_global_effect():
    from lightgbm import LGBMRegressor
    s, p, c, up = _shop(); N, T = s.shape; L, G = [], []
    for i in range(N):
        b = np.array([s[i, max(0, t - 8):t].mean() + .5 for t in range(8, T)]); r = s[i, 8:] / b; q = p[i, 8:]; L.append(r[q].mean() / max(r[~q].mean(), .05) - 1 if q.any() else np.nan)
    X, Y, W = [], [], []
    for t in range(8, T): b = s[:, t - 8:t].mean(axis=1) + .5; X.append(np.column_stack([p[:, t], c, p[:, t - 8:t].sum(axis=1), np.log(b), s[:, t - 1] / b])); Y.append(s[:, t] / b); W.append(b)
    X = np.vstack(X); m = LGBMRegressor(objective="poisson", n_estimators=200, learning_rate=.05, num_leaves=15, min_child_samples=40, verbose=-1, n_jobs=2).fit(X, np.concatenate(Y), sample_weight=np.concatenate(W)); Z = X[-N:].copy(); Z[:, 0] = 1; u = m.predict(Z); Z[:, 0] = 0; G = u / m.predict(Z) - 1
    fig, axes = plt.subplots(1, 2, figsize=(9, 3.5), sharey=True); r = np.random.default_rng(1)
    for ax, v, t in zip(axes, (np.array(L), G), ("separate estimates", "global model")):
        ax.scatter(c + r.uniform(-.25, .25, N), 100 * v, s=12, color=BLUE, alpha=.55, lw=0); [ax.plot([k - .35, k + .35], [100 * up[k]] * 2, color=INK, lw=2) for k in range(4)]; ax.set_xticks(range(4), [f"category {k + 1}" for k in range(4)]); ax.set_title(t)
    axes[0].set_ylabel("effect of a promotion in %"); axes[0].set_ylim(-60, 260); return fig


@figure
def combination_weight():
    w = np.linspace(0, 1, 101); fig, ax = plt.subplots(figsize=(7.6, 3.6))
    for r, c in ((.9, ORANGE), (.5, AQUA), (0., BLUE)): v = np.sqrt(w**2 + 1.69 * (1 - w)**2 + 2.6 * w * (1 - w) * r); i = v.argmin(); ax.plot(w, v, color=c, lw=2.4); ax.scatter([w[i]], [v[i]], color=c, s=42, zorder=3); ax.text(.36, v[36] + .015, f"correlation {r:g}")
    ax.set_xlabel("weight of the better forecast"); ax.set_ylabel("error of the combination"); ax.set_ylim(.7, 1.35); return fig


@figure
def impulse_responses():
    import pandas as pd
    from statsmodels.datasets import macrodata
    from statsmodels.tsa.api import VAR
    d = macrodata.load_pandas().data; n = ["growth", "unemployment", "inflation", "interest rate"]; Y = np.column_stack([400 * np.diff(np.log(d["realgdp"])), np.diff(d["unemp"]), 400 * np.diff(np.log(d["cpi"])), np.diff(d["tbilrate"])]); r = VAR(Y).fit(1); ir = r.irf(10); v = ir.orth_irfs[:, :, 0]; se = ir.stderr(orth=True)[:, :, 0]; fig, axes = plt.subplots(1, 4, figsize=(10, 2.7))
    for i, ax in enumerate(axes): ax.fill_between(range(11), v[:, i] - 1.96 * se[:, i], v[:, i] + 1.96 * se[:, i], color=BLUE, alpha=.16, lw=0); ax.plot(v[:, i], color=BLUE, lw=2.2); ax.axhline(0, color="#999999", lw=1); ax.set_title(n[i]); ax.set_xlabel("quarters")
    return fig


@figure
def granger_matrix():
    from statsmodels.datasets import macrodata
    d = macrodata.load_pandas().data; n = ["growth", "unemployment", "interest rate"]; Y = np.column_stack([100 * np.diff(np.log(d["realgdp"])), np.diff(d["unemp"]), np.diff(d["tbilrate"])]); M = np.full((3, 3), np.nan); L = lambda j: [Y[1:-1, j], Y[:-2, j]]
    ssr = lambda X, j: np.sum((Y[2:, j] - X @ np.linalg.lstsq(X, Y[2:, j], rcond=None)[0])**2)
    for i in range(3):
        o = np.column_stack([np.ones(len(Y) - 2)] + L(i)); s = ssr(o, i)
        for j in range(3):
            if i != j: M[i, j] = 100 * (1 - ssr(np.column_stack([o] + L(j)), i) / s)
    fig, ax = plt.subplots(figsize=(6.4, 3.3)); ax.imshow(np.nan_to_num(M), cmap="Blues", vmin=0, vmax=max(25, np.nanmax(M) * 1.3), aspect="auto"); ax.grid(False); ax.set_xticks(range(3), n); ax.set_yticks(range(3), n); ax.set_xlabel("additional series"); ax.set_ylabel("predicted series"); [s.set_visible(False) for s in ax.spines.values()]
    for i in range(3):
        for j in range(3): ax.text(j, i, "–" if i == j else f"{M[i, j]:.0f}%", ha="center", va="center", color=MUTED if i == j else INK)
    return fig


@figure
def cointegration():
    r = np.random.default_rng(8); T = 300; best = None
    for _ in range(200):
        a, b = r.normal(size=(2, T)).cumsum(axis=1); c = np.corrcoef(a, b)[0, 1]
        if c > .85: break
    x = r.normal(size=T).cumsum(); z = np.zeros(T); e = r.normal(size=T)
    for t in range(1, T): z[t] = .8 * z[t - 1] + e[t]
    fig, axes = plt.subplots(2, 2, figsize=(9.2, 5), sharex=True, gridspec_kw=dict(height_ratios=[1.6, 1]))
    for k, (u, v, t) in enumerate(((a, b, "independent walks"), (x, x + z + 4, "cointegrated"))): s, i = np.polyfit(u, v, 1); axes[0, k].plot(u, color=BLUE, lw=1.3); axes[0, k].plot(v, color=ORANGE, lw=1.3); axes[0, k].set_title(f"{t}, correlation {np.corrcoef(u, v)[0, 1]:.2f}"); axes[1, k].plot(v - s * u - i, color=INK, lw=1); axes[1, k].axhline(0, color="#999999", lw=1); axes[1, k].set_xlabel("time")
    axes[1, 0].set_ylabel("residuals"); return fig


@figure
def consumption_income():
    from statsmodels.datasets import macrodata
    d = macrodata.load_pandas().data; t = 1959 + np.arange(len(d)) / 4; c, i = np.log(d["realcons"]), np.log(d["realdpi"]); fig, (a, b) = plt.subplots(1, 2, figsize=(9.2, 3.2)); a.plot(t, i, color=ORANGE, lw=1.8); a.plot(t, c, color=BLUE, lw=1.8); a.text(1975, 8.5, "income", ha="right"); a.text(1984, 8.18, "consumption"); a.set_title("logarithms"); b.plot(t, 100 * np.exp(c - i), color=INK, lw=1.3); b.set_title("consumption in percent of income"); return fig


def _sp():
    import arch.data.sp500, warnings
    warnings.simplefilter("ignore"); return 100 * np.log(arch.data.sp500.load()["Adj Close"]).diff().dropna()


@figure
def sp500_returns():
    r = _sp(); fig, ax = plt.subplots(figsize=(9, 3.1)); ax.plot(r.index, r, color=BLUE, lw=.6); ax.set_ylabel("return in %"); return fig


@figure
def garch_volatility():
    from arch import arch_model
    r = _sp(); v = 2 * arch_model(r).fit(disp="off").conditional_volatility; k = (r.index >= "2006-01-01") & (r.index < "2013-01-01"); fig, ax = plt.subplots(figsize=(9, 3.4)); ax.plot(r.index[k], r[k], color="#8fa0b3", lw=.7); [ax.plot(r.index[k], s * v[k], color=ORANGE, lw=1.4) for s in (1, -1)]; ax.set_ylabel("return in %"); return fig


@figure
def news_impact():
    from arch import arch_model
    r = _sp(); x = np.linspace(-5, 5, 201); fig, ax = plt.subplots(figsize=(7.4, 3.6)); v0 = 1.2**2; g = arch_model(r).fit(disp="off").params; j = arch_model(r, o=1, dist="t").fit(disp="off").params
    a = np.sqrt(g["omega"] + g["alpha[1]"] * x**2 + g["beta[1]"] * v0); b = np.sqrt(j["omega"] + (j["alpha[1]"] + j["gamma[1]"] * (x < 0)) * x**2 + j["beta[1]"] * v0); ax.plot(x, a, color=BLUE, lw=2.4); ax.plot(x, b, color=ORANGE, lw=2.4); ax.text(5.1, a[-1], "GARCH", va="center"); ax.text(5.1, b[-1], "GJR", va="center"); ax.set_xlim(-5, 6.3); ax.set_xlabel("shock in %"); ax.set_ylabel("volatility of the next day in %"); ax.set_ylim(0, None); return fig


@figure
def interval_coverage():
    import warnings; warnings.simplefilter("ignore")
    from statsmodels.tsa.arima.model import ARIMA
    e = _data()[1]; y = e.to_numpy(); t = e.index; fig, ax = plt.subplots(figsize=(9, 3.7)); ax.plot(t[96:], y[96:], color="#8fa0b3", lw=1.3)
    for o in (117, 141, 165, 201, 225):
        f = ARIMA(y[:o], order=(1, 1, 0), seasonal_order=(0, 1, 1, 12)).fit().get_forecast(12); c = f.conf_int(alpha=.1); ax.fill_between(t[o:o + 12], c[:, 0], c[:, 1], color=ORANGE if o == 165 else BLUE, alpha=.22, lw=0); ax.plot(t[o:o + 12], f.predicted_mean, color=ORANGE if o == 165 else BLUE, lw=1.6)
    ax.set_ylabel("turnover"); return fig


@figure
def pinball_loss():
    x = np.linspace(-2, 2, 401); fig, ax = plt.subplots(figsize=(7, 3.4))
    for t, c in ((.1, ORANGE), (.5, AQUA), (.9, BLUE)): v = np.where(x >= 0, t * x, (t - 1) * x); ax.plot(x, v, color=c, lw=2.4); ax.text(2.05, v[-1], f"τ = {t}", va="center")
    ax.set_xlim(-2, 2.5); ax.set_xlabel("true value minus forecast"); ax.set_ylabel("loss"); return fig


@figure
def quantile_demand():
    import pandas as pd
    from sklearn.ensemble import HistGradientBoostingRegressor
    y = _data()[3]; d = y.index.normalize(); D = y.groupby(d).mean(); b = y.shift(168) + .5 * (D.shift(1) - D.shift(8)).reindex(d).to_numpy(); X = pd.DataFrame({"h": y.index.hour, "w": y.index.dayofweek, "l": D.shift(1).reindex(d).to_numpy() - 9}, index=y.index)
    for k in (24, 48, 336): X[f"l{k}"] = y.shift(k) - b
    a = X.notna().all(axis=1) & (y.index < "2012-04-11"); w = (y.index >= "2012-04-16") & (y.index < "2012-04-23"); Q = {t: b[w] + HistGradientBoostingRegressor(loss="quantile", quantile=t, max_iter=100, learning_rate=.05, max_leaf_nodes=8, min_samples_leaf=40, random_state=0).fit(X[a], (y - b)[a]).predict(X[w]) for t in (.05, .25, .5, .75, .95)}
    fig, ax = plt.subplots(figsize=(9, 3.7)); ax.fill_between(y.index[w], Q[.05], Q[.95], color=BLUE, alpha=.15, lw=0); ax.fill_between(y.index[w], Q[.25], Q[.75], color=BLUE, alpha=.3, lw=0); ax.plot(y.index[w], Q[.5], color=BLUE, lw=1.6); ax.plot(y.index[w], y[w], color=INK, lw=1.2); import matplotlib.dates as md; ax.xaxis.set_major_locator(md.DayLocator()); ax.xaxis.set_major_formatter(md.DateFormatter("%a %d %b")); ax.set_ylabel("demand in GW"); return fig


@figure
def pit_histograms():
    from scipy.stats import norm
    y = np.random.default_rng(0).normal(size=5000); fig, axes = plt.subplots(1, 4, figsize=(9.6, 2.6), sharey=True)
    for ax, (t, m, s) in zip(axes, (("calibrated", 0, 1), ("too narrow", 0, .5), ("too wide", 0, 2), ("forecast too low", -.7, 1))): ax.hist(norm.cdf(y, m, s), 10, (0, 1), density=True, color=BLUE, rwidth=.92); ax.axhline(1, color=INK, lw=1, ls=":"); ax.set_title(t); ax.set_xlabel("PIT"); ax.grid(axis="x", visible=False)
    return fig


@figure
def adaptive_conformal():
    r = np.random.default_rng(0); n = 2000; e = np.where(np.arange(n) < 1000, 1., 2.) * r.normal(size=n); s = np.abs(e); q = np.quantile(s[:300], .9); a, w = .1, np.full(n, np.nan)
    for t in range(50, n): w[t] = 8 if a <= 0 else np.quantile(s[max(0, t - 200):t], 1 - a); a += .02 * (.1 - (s[t] > w[t]))
    fig, (x, z) = plt.subplots(2, 1, figsize=(9, 4.8), sharex=True, gridspec_kw=dict(height_ratios=[1.6, 1])); k = np.arange(n); x.plot(k, e, color="#b4bcc5", lw=.6)
    for g in (1, -1): x.plot(k[300:], g * w[300:], color=BLUE, lw=1.5); x.plot(k[300:], np.full(n - 300, g * q), color=ORANGE, lw=1.8)
    x.set_ylim(-7.5, 7.5); x.set_ylabel("error"); m = lambda v: np.convolve(v, np.ones(100) / 100, "valid"); z.plot(k[399:], m((s <= w)[300:]), color=BLUE, lw=1.6); z.plot(k[399:], m((s <= q)[300:]), color=ORANGE, lw=1.6); z.axhline(.9, color=INK, lw=1, ls=":"); z.set_ylabel("coverage"); z.set_ylim(.4, 1.02); z.set_xlabel("time"); z.set_xlim(300, n); z.text(1500, .5, "fixed"); z.text(1500, .96, "adaptive"); return fig


@figure
def deepar_forecasts():
    import torch
    src = open(Path(__file__).resolve().parents[2] / "courses/time-series-forecasting/32-recurrent-networks.mdx").read().split("```python\n")[1:6]; ns = {}
    for b in src[:4]: exec(b.split("```")[0].replace("print(", "(lambda *a, **k: None)("), ns)
    exec(src[4].split("```")[0].split("error = base")[0], ns); torch.manual_seed(1); p = ns["sample"](104, 12, 200); s = ns["sales"]; o = np.argsort(s.mean(axis=1)); pr = ns["promo"][:, 104:116]; c = [k for k in o if pr[k].sum() in (2, 3)]; pick = [c[int(len(c) * q)] for q in (.15, .5, .8, .97)]
    fig, axes = plt.subplots(2, 2, figsize=(9.2, 4.8), sharex=True)
    for ax, k in zip(axes.ravel(), pick): ax.plot(range(60, 116), s[k, 60:116], color="#8fa0b3", lw=1.3); h = np.arange(104, 116); ax.fill_between(h, *np.quantile(p[k], [.05, .95], axis=0), color=BLUE, alpha=.18, lw=0); ax.plot(h, np.median(p[k], axis=0), color=BLUE, lw=2); ax.axvline(103.5, color=MUTED, lw=1, ls=":"); ax.set_ylim(0, None)
    [a.set_xlabel("week") for a in axes[1]]; [a.set_ylabel("sales") for a in axes[:, 0]]; return fig


@figure
def nbeats_structure():
    fig, ax = plt.subplots(figsize=(9, 3.9)); ax.axis("off"); ax.set_xlim(-.9, 9.9); ax.set_ylim(-.6, 4); ar = lambda a, b, **k: ax.annotate("", b, a, arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.2, shrinkA=0, shrinkB=0, **k))
    circ = lambda x, y, t, c: (ax.add_patch(plt.Circle((x, y), .2, facecolor="white", edgecolor=c, lw=1.5, zorder=3)), ax.text(x, y, t, ha="center", va="center", zorder=4))
    ax.text(-.05, 3.2, "window", ha="right", va="center"); ar((0, 3.2), (.9 + 1.25, 3.2))
    for i in range(3):
        x = 1 + 2.9 * i; ax.add_patch(plt.Rectangle((x - .55, 1.35), 1.1, .9, facecolor="#d3e5fa", edgecolor=BLUE, lw=1.5)); ax.text(x, 1.8, f"block {i + 1}", ha="center", va="center"); ar((x, 3.2), (x, 2.25)); circ(x + 1.35, 3.2, "−", BLUE); ax.plot([x + .55, x + 1.35], [1.8, 1.8], color=INK, lw=1.2); ar((x + 1.35, 1.8), (x + 1.35, 3)); ax.text(x + .62, 1.5, "backcast", color=MUTED, fontsize=9.5)
        ar((x, 1.35), (x, .5)); circ(x, .3, "+", ORANGE); ax.text(x + .1, .85, "forecast", color=MUTED, fontsize=9.5)
        if i < 2: ar((x + 1.55, 3.2), (x + 1.35 + 2.7, 3.2)); ar((x + .2, .3), (x + 2.7, .3))
        else: ar((x + 1.55, 3.2), (x + 2.1, 3.2)); ax.text(x + 2.1, 3.48, "rest", ha="center"); ar((x + .2, .3), (x + 1.55, .3)); ax.text(x + 1.62, .3, "forecast", va="center")
    return fig


@figure
def nbeats_decomposition():
    import torch
    src = open(Path(__file__).resolve().parents[2] / "courses/time-series-forecasting/33-n-beats.mdx").read().split("```python\n")[1:5]; ns = {}
    for b in (src[0], src[2], src[3]): exec(b.split("```")[0].replace("print(", "(lambda *a, **k: None)("), ns)
    q, m, Y, X = ns["parts"], ns["mb"].numpy(), ns["Yb"].numpy(), ns["Xb"].numpy(); i = 14; k = m[i, 0]; f = [v.detach().numpy()[i] for v in q]; h = np.arange(24); fig, axes = plt.subplots(1, 3, figsize=(9.4, 2.9), gridspec_kw=dict(width_ratios=[2, 1, 1]))
    a, b, c = axes; a.plot(np.arange(-72, 0), (1 + X[i, -72:]) * k, color="#9aa5b1", lw=1.3); a.plot(h, (1 + Y[i]) * k, color="#9aa5b1", lw=1.3); a.plot(h, (1 + sum(f)) * k, color=BLUE, lw=2.2); a.axvline(-.5, color=MUTED, lw=1, ls=":"); a.set_title("demand in GW"); b.plot(h, (1 + f[0] + f[1]) * k, color=ORANGE, lw=2.2); b.set_title("trend"); r = (1 + X[i, -72:]) * k; b.set_ylim(r.min(), r.max()); c.plot(h, (f[2] + f[3]) * k, color=AQUA, lw=2.2); c.axhline(0, color="#999999", lw=1); c.set_title("season"); [x.set_xlabel("hour") for x in axes]; return fig


@figure
def patches():
    r = np.random.default_rng(2); t = np.arange(96); y = np.sin(2 * np.pi * t / 24) + .4 * np.sin(4 * np.pi * t / 24 + 1) + .008 * t + r.normal(0, .12, 96); fig, ax = plt.subplots(figsize=(9, 3.6))
    for i in range(12):
        ax.axvspan(8 * i - .4, 8 * i + 7.4, color="#eaf2fd" if i % 2 else "#dbe9fb", lw=0, zorder=0); ax.plot(t[8 * i:8 * i + 8], y[8 * i:8 * i + 8], color=BLUE, lw=1.8); ax.add_patch(plt.Rectangle((8 * i + 1, -3.1), 5, .55, facecolor="#fde0d2", edgecolor=ORANGE, lw=1.2)); ax.text(8 * i + 3.5, -2.83, str(i + 1), ha="center", va="center")
    for j, w in ((8, 2.6), (5, 1.9), (2, 1.3), (10, .8)): ax.annotate("", (8 * j + 3.5, -3.15), (91.5, -3.15), arrowprops=dict(arrowstyle="-", color=INK, lw=w, connectionstyle="arc3,rad=-.22"))
    ax.set_ylim(-5.4, 2.6); ax.set_xlim(-1, 96.5); ax.set_yticks([]); ax.grid(False); ax.set_xlabel("time"); ax.text(0, -5, "attention of the last patch", color=MUTED); return fig


@figure
def zero_shot():
    import torch
    src = open(Path(__file__).resolve().parents[2] / "courses/time-series-forecasting/34-attention-foundation-models.mdx").read().split("```python\n")[1:5]; ns = {}
    for b in src: exec(b.split("```")[0].replace("print(", "(lambda *a, **k: None)("), ns)
    fig, axes = plt.subplots(1, 3, figsize=(9.6, 2.9))
    for ax, (n, (y, m, s)), o in zip(axes, ns["real"].items(), (200, 400, 24 * 50)):
        with torch.no_grad(): f = ns["net"](torch.tensor(y[None, o - 96:o], dtype=torch.float32)).numpy()[0]
        ax.plot(np.arange(-96, 24), y[o - 96:o + 24], color="#9aa5b1", lw=1.2); ax.plot(np.arange(24), f, color=BLUE, lw=2); ax.axvline(-.5, color=MUTED, lw=1, ls=":"); ax.set_title(n); ax.set_xlabel("hours" if "hour" in n else "months")
    return fig


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name in sys.argv[1:] or FIGS:
        fig = FIGS[name](); fig.tight_layout(); fig.savefig(OUT / f"{name}.png", dpi=160, facecolor="white"); plt.close(fig); print(name)
