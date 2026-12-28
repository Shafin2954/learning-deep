#!/usr/bin/env python3
"""Draw the explanatory figures of the Math & Optimization course.

    python tools/figures/math_optimization.py            # all figures
    python tools/figures/math_optimization.py dot-sign   # only these

Files go to web/public/figures/math-optimization/<name>.png. Names describe the picture, not the
chapter number, so renumbering a course never breaks a link.
"""
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

OUT = Path(__file__).resolve().parents[2] / "web/public/figures/math-optimization"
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


def point_direction():
    fig, ax = plt.subplots(figsize=(6.2, 3.9))
    a, b = np.array([1.0, 1.0]), np.array([4.0, 3.0])
    plane(ax, (-0.3, 6.6), (-0.3, 4.2))
    arrow(ax, a, b, ORANGE); arrow(ax, (3, 0.5), (6, 2.5), ORANGE)
    ax.scatter(*np.array([a, b]).T, s=80, color=BLUE, zorder=5)
    label(ax, (0.45, 0.4), "A = (1, 1)"); label(ax, (3.4, 3.3), "B = (4, 3)")
    label(ax, (1.0, 2.35), "B − A = (3, 2)"); label(ax, (4.75, 1.0), "same direction,\nsomewhere else")
    return fig


def dot_sign():
    fig, axes = plt.subplots(1, 3, figsize=(9.2, 3.3))
    a = np.array([2.0, 1.0])
    for ax, b, t in zip(axes, ([1.0, 2.0], [-1.0, 2.0], [-2.0, 0.5]),
                        ("same way: a·b = 4", "at a right angle: a·b = 0", "against: a·b = −3.5")):
        plane(ax, (-2.6, 2.6), (-0.6, 2.6)); arrow(ax, (0, 0), a, BLUE); arrow(ax, (0, 0), b, ORANGE)
        label(ax, a + [0.08, 0.1], "a"); label(ax, np.array(b) + [0.1, 0.1], "b"); ax.set_title(t)
        ax.set_xticks([-2, -1, 0, 1, 2]); ax.set_yticks([0, 1, 2])
    return fig


def projection():
    fig, ax = plt.subplots(figsize=(6.2, 3.7))
    a, p = np.array([3.0, 1.0]), np.array([2.0, 2.0])
    plane(ax, (-0.3, 4.6), (-0.3, 3.2))
    ax.plot([0, 3.1], [0, 3.1], color="#bdbdbd", lw=1.5, ls="--", zorder=2)
    arrow(ax, (0, 0), a, BLUE); arrow(ax, (0, 0), p, ORANGE)
    ax.plot(*np.array([a, p]).T, color=AQUA, lw=2.4, zorder=3)
    s = 0.17; u, v = np.array([-1, -1]) * s, np.array([1, -1]) * s
    ax.plot(*np.array([p + u, p + u + v, p + v]).T, color=MUTED, lw=1.2)
    label(ax, (3.08, 0.85), "a = (3, 1)"); label(ax, (0.55, 2.05), "shadow (2, 2)")
    label(ax, (2.65, 1.65), "leftover (1, −1)"); label(ax, (3.1, 2.85), "direction of b")
    return fig


def unit_balls():
    fig, ax = plt.subplots(figsize=(5.2, 4.6)); plane(ax, (-1.5, 1.95), (-1.45, 1.45))
    t = np.linspace(0, 2 * np.pi, 801); u = np.array([np.cos(t), np.sin(t)])
    for p, c in ((1, BLUE), (2, ORANGE), (np.inf, AQUA)):
        n = np.abs(u).max(0) if p == np.inf else (np.abs(u) ** p).sum(0) ** (1 / p)
        ax.plot(*(u / n), color=c, lw=2.4)
    for xy, xt, s in (((0.62, -0.38), (1.12, -0.38), "$L_1$ diamond"), ((0.707, 0.707), (1.12, 0.45), "$L_2$ circle"),
                      ((1, 1), (1.12, 1.15), "$L_\\infty$ square")):
        ax.annotate(s, xy=xy, xytext=xt, color=INK, va="center", arrowprops=dict(arrowstyle="-", color=MUTED, lw=0.8))
    ax.set_xticks([-1, 0, 1]); ax.set_yticks([-1, 0, 1])
    return fig


def shrinkage():
    fig, ax = plt.subplots(figsize=(6.2, 4.0)); z = np.linspace(-2, 2, 401); lam = 0.5
    ax.plot(z, z, color="#9a9a9a", lw=1.5, ls="--"); ax.plot(z, z / (1 + lam), color=BLUE, lw=2.4)
    ax.plot(z, np.sign(z) * np.maximum(np.abs(z) - lam, 0), color=ORANGE, lw=2.4)
    ax.set_xlim(-2, 2.75); ax.set_ylim(-2.1, 2.1)
    for y, s in ((2.0, "no penalty"), (1.17, ""), (1.5, "")):
        if s: ax.text(2.05, y, s, va="center")
    ax.text(2.05, 1.6, "$L_1$: subtract", va="center"); ax.text(2.05, 1.22, "$L_2$: divide", va="center")
    ax.annotate("$L_1$ is exactly zero here", xy=(0.2, 0), xytext=(0.05, -1.25), arrowprops=dict(arrowstyle="-", color=MUTED, lw=0.8))
    ax.set_xlabel("weight without a penalty"); ax.set_ylabel("weight with the penalty")
    return fig


def mahalanobis():
    rng = np.random.default_rng(0); S = np.array([[1, 0.9], [0.9, 1]]); X = rng.multivariate_normal([0, 0], S, 700)
    L = np.linalg.cholesky(S); P = np.array([[1.5, 1.5], [1.5, -1.5]])
    fig, axes = plt.subplots(1, 2, figsize=(8.4, 5.4)); t = np.linspace(0, 2 * np.pi, 200); c = np.array([np.cos(t), np.sin(t)])
    for ax, M, T in ((axes[0], np.eye(2), "the data as measured"), (axes[1], np.linalg.inv(L), "after undoing the correlation")):
        Y, Q = X @ M.T, P @ M.T
        ax.scatter(*Y.T, s=9, color="#b6d5f8", zorder=2)
        for r in (1, 2, 3): ax.plot(*(M @ L @ (r * c)), color=MUTED, lw=1, zorder=3)
        ax.scatter(*Q[0], s=90, color=BLUE, edgecolor="white", lw=1.5, zorder=5); ax.scatter(*Q[1], s=90, color=ORANGE, edgecolor="white", lw=1.5, zorder=5)
        plane(ax, (-4, 4), (-7.4, 4)); ax.set_title(T)
        label(ax, Q[0] + [0.25, 0.25], "ordinary"); label(ax, Q[1] + [-1.0 if M[1, 0] else 0.1, 0.35 if M[1, 0] else -0.75], "strange")
    axes[0].set_xlabel("height (standard units)"); axes[0].set_ylabel("weight (standard units)")
    return fig


def distance_concentration():
    rng = np.random.default_rng(0); fig, axes = plt.subplots(4, 1, figsize=(6.4, 5.2), sharex=True)
    for ax, d in zip(axes, (2, 10, 100, 1000)):
        D = np.linalg.norm(rng.random((4000, d)) - rng.random((4000, d)), axis=1)
        ax.hist(D / D.mean(), bins=np.linspace(0, 2.4, 97), color=BLUE); ax.set_yticks([]); ax.spines["left"].set_visible(False)
        ax.grid(axis="y", visible=False); ax.text(2.4, ax.get_ylim()[1] * 0.55, f"{d:,} dimensions", ha="right"); ax.tick_params(length=0)
    axes[-1].set_xlabel("distance between two random points (1 = the average distance)")
    return fig


def skewed_basis():
    fig, axes = plt.subplots(1, 2, figsize=(9.2, 4.0)); x = np.array([4.0, 2.0])
    for ax, b1, b2, c, T in ((axes[0], np.array([1.0, 0]), np.array([0, 1.0]), (4, 2), "standard blocks: 4 and 2"),
                             (axes[1], np.array([1.0, 1.0]), np.array([1.0, -1.0]), (3, 1), "tilted blocks: 3 and 1")):
        ax.grid(False); plane(ax, (-0.6, 5.2), (-1.3, 3.6))
        for k in range(-12, 13):
            for u, v in ((b1, b2), (b2, b1)):
                q = np.array([k * u - 20 * v, k * u + 20 * v]); ax.plot(*q.T, color=GRID, lw=0.9, zorder=0)
        m = c[0] * b1; arrow(ax, (0, 0), m, BLUE); arrow(ax, m, x, ORANGE)
        ax.scatter(*x, s=80, color=INK, zorder=5); label(ax, x + [0.12, 0.15], "x"); ax.set_title(T)
        label(ax, m / 2 + ([-0.3, -0.45] if b1[1] == 0 else [-1.0, 0.25]), f"{c[0]} × first"); label(ax, (m + x) / 2 + ([-1.65, -0.1] if b1[1] == 0 else [0.2, 0.15]), f"{c[1]} × second")
    return fig


def gram_schmidt():
    fig, axes = plt.subplots(1, 3, figsize=(9.4, 3.3)); a1, a2 = np.array([2.0, 0]), np.array([1.5, 1.5]); p = np.array([1.5, 0])
    for ax, T in zip(axes, ("1. two arrows", "2. remove the shadow", "3. rescale to length 1")):
        plane(ax, (-0.3, 2.5), (-0.45, 2.0)); ax.set_title(T)
    arrow(axes[0], (0, 0), a1, BLUE); arrow(axes[0], (0, 0), a2, ORANGE); label(axes[0], (1.75, -0.33), "$a_1$"); label(axes[0], (1.55, 1.55), "$a_2$")
    arrow(axes[1], (0, 0), a2, "#f9c3a6"); axes[1].plot([0, 1.5], [0, 0], color=MUTED, lw=4, solid_capstyle="butt")
    arrow(axes[1], p, a2, ORANGE); label(axes[1], (0.35, -0.33), "shadow"); label(axes[1], (1.6, 0.65), "leftover")
    arrow(axes[2], (0, 0), (1, 0), BLUE); arrow(axes[2], (0, 0), (0, 1), ORANGE); label(axes[2], (0.85, -0.33), "$q_1$"); label(axes[2], (0.1, 1.05), "$q_2$")
    return fig


FIGS = {f.__name__.replace("_", "-"): f for f in (point_direction, dot_sign, projection, unit_balls, shrinkage, mahalanobis,
        distance_concentration, skewed_basis, gram_schmidt)}

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name in sys.argv[1:] or FIGS:
        fig = FIGS[name](); fig.tight_layout(); fig.savefig(OUT / f"{name}.png", dpi=160, facecolor="white"); plt.close(fig); print(name)
