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


def grid_map():
    A = np.array([[2, 1], [0.5, 1.5]]); fig, axes = plt.subplots(1, 2, figsize=(9.2, 4.4))
    for ax, M, T in ((axes[0], np.eye(2), "input"), (axes[1], A, "output")):
        ax.grid(False); plane(ax, (-3.2, 4.2), (-2.6, 3.4)); ax.set_title(T)
        for k in range(-9, 10):
            for q in (np.array([[k, k], [-9, 9]]), np.array([[-9, 9], [k, k]])): ax.plot(*(M @ q), color="#d9d9d9", lw=0.9, zorder=0)
        ax.fill(*(M @ np.array([[0, 1, 1, 0], [0, 0, 1, 1]])), color="#cce3fd", zorder=1)
        arrow(ax, (0, 0), M[:, 0], BLUE); arrow(ax, (0, 0), M[:, 1], ORANGE)
    label(axes[0], (0.75, -0.6), "$e_1$"); label(axes[0], (-0.75, 0.85), "$e_2$")
    label(axes[1], (2.1, 0.25), "(2, 0.5)"); label(axes[1], (0.0, 1.8), "(1, 1.5)")
    return fig


def order_matters():
    R, S = np.array([[0, -1], [1, 0]]), np.array([[1, 1], [0, 1]])
    F = np.array([[0, .3, .3, .8, .8, .3, .3, 1, 1, 0], [0, 0, .7, .7, 1, 1, 1.4, 1.4, 1.7, 1.7]])
    fig, axes = plt.subplots(1, 3, figsize=(9.4, 3.7))
    for ax, M, T in zip(axes, (np.eye(2), R @ S, S @ R), ("original", "shear, then rotate", "rotate, then shear")):
        plane(ax, (-2.2, 2.9), (-0.4, 3.0)); ax.fill(*(M @ F), color=BLUE); ax.set_title(T)
    return fig


def null_and_row_space():
    fig, axes = plt.subplots(1, 2, figsize=(9.4, 4.5)); t = np.array([-9, 9])
    ax = axes[0]; plane(ax, (-3.4, 3.8), (-2.6, 3.4)); ax.set_title("input space")
    ax.plot(t, 2 * t, color=BLUE, lw=2.4); ax.plot(2 * t, -t, color=ORANGE, lw=2.4); ax.plot(2 * t + 1, -t + 2, color=ORANGE, lw=1.6, ls="--")
    ax.scatter([1, 3, -1], [2, 1, 3], s=60, color=INK, zorder=5)
    label(ax, (-2.95, -2.2), "row space"); label(ax, (1.55, -1.75), "null space"); label(ax, (1.55, 2.35), "all map to (5, 10)")
    ax = axes[1]; plane(ax, (-6, 12), (-3, 12)); ax.set_title("output space"); ax.plot(t, 2 * t, color=BLUE, lw=2.4)
    ax.scatter([5], [10], s=60, color=INK, zorder=5); label(ax, (5.7, 9.6), "(5, 10)"); label(ax, (2.8, 3.6), "column space")
    return fig


def conditioning_lines():
    fig, axes = plt.subplots(1, 2, figsize=(9.2, 3.9)); x = np.linspace(-1, 3, 2)
    for ax, m, T in ((axes[0], -1.0, "well conditioned"), (axes[1], 0.85, "ill conditioned")):
        plane(ax, (-0.6, 2.6), (-0.3, 2.3)); ax.set_title(T)
        for s, c in ((1.0, BLUE), (m, ORANGE)):
            ax.fill_between(x, 1 + s * (x - 1) - 0.08, 1 + s * (x - 1) + 0.08, color=c, alpha=0.25, lw=0); ax.plot(x, 1 + s * (x - 1), color=c, lw=2)
        w = 0.16 / abs(1 - m); q = np.array([[1 - w, 1, 1 + w, 1], [1 - w * (1 if m > 0 else 0), 1 + 0.08 * (m < 0), 1 + w * (1 if m > 0 else 0), 1 - 0.08 * (m < 0)]])
        if m > 0: q = np.array([[1 - w, 1, 1 + w, 1], [1 - w * (1 + m) / 2, 1.08, 1 + w * (1 + m) / 2, 0.92]])
        ax.fill(*q, color=INK, zorder=5)
    return fig


def least_squares_plane():
    fig, ax = plt.subplots(figsize=(6.6, 4.1)); ax.set_axis_off(); ax.set_aspect("equal"); ax.set_xlim(-0.2, 7.2); ax.set_ylim(-0.2, 4.4)
    ax.fill([0, 5.2, 7.1, 1.9], [0, 0, 1.9, 1.9], color="#e4f0fe"); o, p, y = np.array([1.4, 0.55]), np.array([5.0, 1.35]), np.array([5.0, 4.0])
    arrow(ax, o, y, BLUE); arrow(ax, o, p, ORANGE); ax.plot(*np.array([p, y]).T, color=AQUA, lw=2.4)
    ax.plot([4.75, 4.75, 5.0], [1.295, 1.555, 1.61], color=MUTED, lw=1.2)
    ax.text(5.1, 4.0, "$y$"); ax.text(5.12, 2.6, "residual $y - X\\hat w$"); ax.text(3.0, 0.55, "$X\\hat w$"); ax.text(2.5, 0.12, "column space of $X$", color=MUTED)
    return fig


def householder():
    fig, ax = plt.subplots(figsize=(6.0, 4.3)); plane(ax, (-0.8, 5.8), (-0.9, 4.6)); x, y = np.array([3, 4.0]), np.array([5.0, 0]); m = (x + y) / 2
    ax.plot([-0.8, 6.4], [-0.4, 3.2], color="#9a9a9a", lw=1.5, ls="--"); arrow(ax, (0, 0), x, BLUE); arrow(ax, (0, 0), y, ORANGE)
    ax.plot(*np.array([x, y]).T, color=MUTED, lw=1, ls=":"); label(ax, (1.9, 4.05), "x = (3, 4)"); label(ax, (3.9, -0.55), "Hx = (5, 0)"); label(ax, (4.75, 2.05), "mirror")
    return fig


def eigen_directions():
    S = np.array([[2.0, 1], [1, 2]]); t = np.linspace(0, 2 * np.pi, 300); c = np.array([np.cos(t), np.sin(t)])
    fig, ax = plt.subplots(figsize=(6.0, 5.2)); plane(ax, (-2.7, 3.1), (-2.5, 2.6)); ax.plot(*c, color="#9a9a9a", lw=1.5); ax.plot(*(S @ c), color=BLUE, lw=1.8)
    r = 1 / np.sqrt(2)
    for k in (-1, 1): ax.plot([-3 * r * 1.4, 3 * r * 1.4], [-3 * r * 1.4 * k, 3 * r * 1.4 * k], color="#d0d0d0", lw=1, ls="--", zorder=0)
    arrow(ax, (0, 0), (3 * r, 3 * r), ORANGE); arrow(ax, (0, 0), (r, -r), ORANGE); arrow(ax, (0, 0), (1, 0), MUTED); arrow(ax, (0, 0), (2, 1), BLUE)
    label(ax, (1.55, 2.3), "stretched by 3"); label(ax, (0.85, -0.98), "stretched by 1"); label(ax, (0.55, -0.24), "(1, 0)"); label(ax, (2.12, 0.92), "(2, 1)")
    return fig


def rayleigh_quotient():
    a = np.linspace(-90, 180, 500); R = 2 + np.sin(2 * np.radians(a)); fig, ax = plt.subplots(figsize=(6.6, 3.6)); ax.plot(a, R, color=BLUE, lw=2.2)
    ax.scatter([45, -45, 135], [3, 1, 1], color=ORANGE, s=50, zorder=5); ax.set_xticks([-90, -45, 0, 45, 90, 135, 180]); ax.set_ylim(0.6, 3.5); ax.set_yticks([1, 2, 3])
    label(ax, (53, 3.12), "first eigenvector, value 3"); label(ax, (-38, 0.78), "second eigenvector, value 1")
    ax.set_xlabel("direction of x in degrees"); ax.set_ylabel("R(x)"); return fig


def power_iteration():
    S = np.array([[2.0, 1], [1, 2]]); fig, ax = plt.subplots(figsize=(5.6, 4.6)); plane(ax, (-0.35, 1.45), (-0.85, 1.05)); x = np.array([1, -0.85]); t = np.linspace(-np.pi / 3, np.pi / 2, 100)
    ax.plot(np.cos(t), np.sin(t), color="#d0d0d0", lw=1.2); ax.plot([-1, 2], [-1, 2], color=ORANGE, lw=1.5, ls="--")
    for k in range(5):
        x = x / np.linalg.norm(x); arrow(ax, (0, 0), x, BLUE); ax.text(*(1.07 * x + [0, -0.03]), f"$x_{k}$"); x = S @ x
    label(ax, (0.12, 0.55), "first eigenvector"); return fig


def repeated_maps():
    k = np.arange(0, 101); fig, ax = plt.subplots(figsize=(6.4, 3.7)); ax.set_yscale("log"); ax.minorticks_off()
    for r, c in ((1.1, ORANGE), (1.0, MUTED), (0.9, BLUE)): ax.plot(k, r ** k, color=c, lw=2.2); ax.text(102, r ** 100, f"$|\\lambda|$ = {r}", va="center")
    ax.set_xlim(0, 122); ax.set_xticks([0, 25, 50, 75, 100]); ax.set_xlabel("number of applications"); ax.set_ylabel("factor"); return fig


def two_group_graph():
    fig, ax = plt.subplots(figsize=(7.2, 3.5)); ax.set_axis_off(); ax.set_aspect("equal"); a = 2 * np.pi * np.arange(5) / 5
    L = np.stack([-1.9 + 1.1 * np.cos(a), 1.1 * np.sin(a)], 1); P = np.vstack([np.roll(L, -1, 0), np.roll(np.stack([1.9 - 1.1 * np.cos(a), 1.1 * np.sin(a)], 1), 0, 0)])
    W = np.kron(np.eye(2), np.ones((5, 5)) - np.eye(5)); W[4, 5] = W[5, 4] = 1; w, V = np.linalg.eigh(np.diag(W.sum(1)) - W); f = V[:, 1] * -np.sign(V[0, 1])
    for i in range(10):
        for j in range(i):
            if W[i, j]: ax.plot(*zip(P[i], P[j]), color="#c4c4c4", lw=1.3, zorder=1)
    ax.scatter(*P.T, s=190, color=[BLUE if v < 0 else ORANGE for v in f], zorder=3)
    for p, v in zip(P, f):
        o = p - [np.sign(p[0]) * 1.9, 0]; q = p + 0.42 * o / np.linalg.norm(o) + ([0, 0.3] if abs(p[0]) < 1 else [0, 0]); q = p + [0, 0.33] if abs(p[0]) < 1 else q
        ax.text(*q, f"{v:.2f}", ha="center", va="center")
    ax.set_xlim(-3.6, 3.6); ax.set_ylim(-1.6, 1.6); return fig


def svd_steps():
    A = np.array([[3.0, 0], [4, 5]]) / 3; U, s, Vt = np.linalg.svd(A); t = np.linspace(0, 2 * np.pi, 300); c = np.array([np.cos(t), np.sin(t)])
    fig, axes = plt.subplots(1, 4, figsize=(11.2, 3.2))
    for ax, M, T in zip(axes, (np.eye(2), Vt, np.diag(s) @ Vt, A), ("input", "after $V^\\top$", "after $\\Sigma V^\\top$", "after $U\\Sigma V^\\top = A$")):
        plane(ax, (-2.5, 2.5), (-2.5, 2.5)); ax.plot(*(M @ c), color="#9a9a9a", lw=1.6); arrow(ax, (0, 0), M @ Vt[0], BLUE); arrow(ax, (0, 0), M @ Vt[1], ORANGE); ax.set_title(T); ax.set_xticks([-2, 0, 2]); ax.set_yticks([-2, 0, 2])
    return fig


def low_rank_image():
    rng = np.random.default_rng(2); yy, xx = np.mgrid[0:128, 0:128] / 128
    img = np.sin(3 * np.pi * xx) * np.cos(2 * np.pi * yy) + 0.6 * np.exp(-((xx - .3) ** 2 + (yy - .6) ** 2) / .02) + 0.8 * ((xx - .7) ** 2 + (yy - .3) ** 2 < .03) + 0.1 * rng.standard_normal((128, 128))
    U, s, Vt = np.linalg.svd(img); fig, axes = plt.subplots(1, 4, figsize=(11.2, 3.1))
    for ax, k in zip(axes, (1, 2, 5, 128)): ax.imshow((U[:, :k] * s[:k]) @ Vt[:k], cmap="gray", vmin=-1.2, vmax=1.8); ax.set_axis_off(); ax.set_title("original" if k == 128 else f"rank {k}")
    return fig


def spectral_filters():
    s = np.logspace(-3, 1, 400); fig, ax = plt.subplots(figsize=(6.6, 3.6)); ax.set_xscale("log"); ax.minorticks_off(); ax.plot(s, s ** 2 / (s ** 2 + 0.01), color=BLUE, lw=2.2); ax.plot([1e-3, 0.1, 0.1, 10], [0, 0, 1, 1], color=ORANGE, lw=2.2)
    ax.set_xlabel("singular value"); ax.set_ylabel("share of the term that is kept"); ax.set_ylim(-0.05, 1.12); label(ax, (0.0125, 0.22), "ridge"); label(ax, (0.13, 0.12), "truncation"); return fig


def pca_axes():
    rng = np.random.default_rng(4); th = np.radians(35); R = np.array([[np.cos(th), -np.sin(th)], [np.sin(th), np.cos(th)]]); X = rng.standard_normal((150, 2)) * [1.5, 0.45] @ R.T; X -= X.mean(0)
    w, V = np.linalg.eigh(X.T @ X / 150); V = V[:, ::-1]; w = w[::-1]; V *= np.sign(V[1]); u = V[:, 0]; fig, ax = plt.subplots(figsize=(6.4, 4.6)); plane(ax, (-3.6, 3.6), (-2.4, 2.6))
    ax.scatter(*X.T, s=13, color="#a9c9f3", zorder=1); q = np.array([0.3, 1.75]); p = (q @ u) * u; ax.plot(*np.array([-4 * u, 4 * u]).T, color="#c4c4c4", lw=1.2, ls="--")
    ax.plot(*np.array([q, p]).T, color=AQUA, lw=2.2); ax.scatter(*q, s=45, color=INK, zorder=6); ax.scatter(*p, s=45, color=AQUA, zorder=6)
    arrow(ax, (0, 0), 2 * np.sqrt(w[0]) * u, BLUE); arrow(ax, (0, 0), 2 * np.sqrt(w[1]) * V[:, 1], ORANGE)
    label(ax, (1.9, 0.95), "first direction"); label(ax, (-2.75, 1.0), "second direction"); label(ax, (0.42, 1.85), "point"); return fig


def scree():
    rng = np.random.default_rng(3); W = rng.standard_normal((30, 5)) * np.linspace(1.5, .35, 5); X = rng.standard_normal((300, 5)) @ W.T + rng.standard_normal((300, 30)); X -= X.mean(0); w = np.linalg.eigvalsh(X.T @ X / 300)[::-1]
    fig, ax = plt.subplots(figsize=(6.6, 3.7)); ax.set_yscale("log"); ax.minorticks_off(); ax.axhspan((1 - np.sqrt(.1)) ** 2, (1 + np.sqrt(.1)) ** 2, color="#ececec", lw=0); ax.plot(range(1, 31), w, "-", color="#b9d3f5", lw=1.2); ax.scatter(range(1, 6), w[:5], color=BLUE, s=34, zorder=4); ax.scatter(range(6, 31), w[5:], color=MUTED, s=22, zorder=4)
    ax.set_xlabel("component"); ax.set_ylabel("eigenvalue"); label(ax, (5.8, 12), "five components carry signal"); label(ax, (17, 2.05), "range expected from noise"); return fig


def rings_kernel_pca():
    rng = np.random.default_rng(0); n = 200; a = rng.uniform(0, 2 * np.pi, 2 * n); r = np.r_[np.ones(n), 0.3 * np.ones(n)]; X = np.stack([r * np.cos(a), r * np.sin(a)], 1) + 0.05 * rng.standard_normal((2 * n, 2)); y = np.r_[np.zeros(n), np.ones(n)] > 0
    K = np.exp(-2 * ((X[:, None] - X[None]) ** 2).sum(-1)); J = np.ones_like(K) / len(K); Kc = K - J @ K - K @ J + J @ K @ J; w, A = np.linalg.eigh(Kc); Z = A[:, ::-1][:, :2] * np.sqrt(w[::-1][:2])
    fig, axes = plt.subplots(1, 2, figsize=(9.0, 3.9))
    for ax, D, T, l in ((axes[0], X, "original data", ("x", "y")), (axes[1], Z, "kernel PCA scores", ("component 1", "component 2"))):
        for m, c in ((~y, BLUE), (y, ORANGE)): ax.scatter(*D[m].T, s=11, color=c)
        ax.set_title(T); ax.set_xlabel(l[0]); ax.set_ylabel(l[1])
    label(axes[0], (0.62, 1.12), "outer ring"); label(axes[0], (-0.22, -0.52), "inner ring"); return fig


def quadratic_shapes():
    g = np.linspace(-1.5, 1.5, 161); X, Y = np.meshgrid(g, g); fig = plt.figure(figsize=(10.4, 3.6))
    from matplotlib.colors import LinearSegmentedColormap as L
    cm = L.from_list("q", [ORANGE, "#f2f2f2", BLUE])
    for i, (A, T) in enumerate((((3, 1, 2), "positive definite"), ((1, 1, 1), "positive semidefinite"), ((1, 2, -1), "indefinite"))):
        ax = fig.add_subplot(1, 3, i + 1, projection="3d"); Z = A[0] * X ** 2 + 2 * A[1] * X * Y + A[2] * Y ** 2
        ax.plot_surface(X, Y, Z, cmap=cm, vmin=-6, vmax=6, lw=0, rstride=5, cstride=5); ax.set_title(T, y=0.96); ax.view_init(28, -58)
        ax.set_xticks([-1, 0, 1]); ax.set_yticks([-1, 0, 1]); ax.zaxis.set_major_locator(plt.MaxNLocator(3)); ax.set_box_aspect((1, 1, 0.8), zoom=1.0)
    return fig


def critical_points():
    x, y = np.meshgrid(np.linspace(-2, 2.2, 300), np.linspace(-2, 2.2, 300)); f = x ** 3 - 3 * x + y ** 2 - x * y; fig, ax = plt.subplots(figsize=(6.0, 4.8)); ax.grid(False)
    ax.contour(x, y, f, levels=np.r_[-4:0:12j, 0.4:8:14j], colors="#b9d3f5", linewidths=1.1, linestyles="solid"); r = np.roots([3, -.5, -3]).real
    s = [(a ** 3 - 3 * a + a * a / 4 - a * a / 2) for a in r]; ax.contour(x, y, f, levels=[max(s)], colors=ORANGE, linewidths=1.8)
    ax.scatter(r, r / 2, color=INK, s=45, zorder=5); label(ax, (1.17, 0.42), "minimum"); label(ax, (-0.78, -0.72), "saddle"); ax.set_xlabel("x"); ax.set_ylabel("y"); return fig


def ellipse_axes():
    A = np.linalg.inv(np.array([[3.0, 1.2], [1.2, 1.0]])); w, V = np.linalg.eigh(A); V *= np.sign(V[1]); t = np.linspace(0, 2 * np.pi, 300); fig, ax = plt.subplots(figsize=(6.4, 4.0)); plane(ax, (-2.4, 2.6), (-1.5, 1.6))
    E = V @ np.diag(w ** -0.5) @ np.array([np.cos(t), np.sin(t)]); ax.plot(*E, color=BLUE, lw=2.2)
    arrow(ax, (0, 0), V[:, 0] / np.sqrt(w[0]), ORANGE); arrow(ax, (0, 0), V[:, 1] / np.sqrt(w[1]), ORANGE)
    label(ax, (0.72, 0.1), "$1/\\sqrt{\\lambda_{\\min}}$"); label(ax, (-1.15, 0.72), "$1/\\sqrt{\\lambda_{\\max}}$"); return fig


def gaussian_conditioning():
    s = np.array([[3.0, 1.2], [1.2, 1.0]]); P = np.linalg.inv(s); x, y = np.meshgrid(np.linspace(-5, 5, 200), np.linspace(-3, 3, 200)); q = P[0, 0] * x ** 2 + 2 * P[0, 1] * x * y + P[1, 1] * y ** 2
    fig, axes = plt.subplots(1, 2, figsize=(9.6, 3.8)); ax = axes[0]; ax.grid(False); ax.contour(x, y, q, levels=[0.5, 1.5, 3, 5, 8], colors=BLUE, linewidths=1.3, linestyles="solid"); ax.axvline(2.5, color=ORANGE, lw=2)
    ax.set_xlabel("observed value $x$"); ax.set_ylabel("unknown value $y$"); label(ax, (2.6, -2.6), "x = 2.5")
    ax = axes[1]; t = np.linspace(-3, 3, 300); n = lambda m, v: np.exp(-(t - m) ** 2 / 2 / v) / np.sqrt(2 * np.pi * v)
    ax.plot(t, n(0, 1), color=BLUE, lw=2.2); ax.plot(t, n(1, 1 - 1.44 / 3), color=ORANGE, lw=2.2); ax.set_xlabel("$y$"); ax.set_ylabel("density"); label(ax, (-2.55, 0.27), "before observing x"); label(ax, (1.55, 0.46), "after x = 2.5"); ax.set_ylim(0, 0.62); return fig


def covariance_eigenvalues():
    from sklearn.covariance import LedoitWolf
    rng = np.random.default_rng(0); d = 100; ev = np.geomspace(10, .5, d); Q = np.linalg.qr(rng.standard_normal((d, d)))[0]; X = rng.standard_normal((60, d)) * np.sqrt(ev) @ Q.T; e = lambda C: np.linalg.eigvalsh(C)[::-1]
    fig, ax = plt.subplots(figsize=(6.6, 3.8)); k = np.arange(1, d + 1)
    for v, c in ((ev, MUTED), (e(np.cov(X.T)), ORANGE), (e(LedoitWolf().fit(X).covariance_), BLUE)): ax.plot(k, v, color=c, lw=2.2)
    ax.set_xlabel("position"); ax.set_ylabel("eigenvalue"); label(ax, (12, 14.5), "sample covariance"); label(ax, (82, 2.9), "shrunk"); label(ax, (42, 3.5), "true"); return fig


def gradient_contours():
    f = lambda x, y: 0.5 * x ** 2 + y ** 2 + 0.4 * x * y; x, y = np.meshgrid(np.linspace(-3, 3, 200), np.linspace(-2.2, 2.2, 200)); fig, ax = plt.subplots(figsize=(6.4, 4.8)); ax.grid(False); ax.set_aspect("equal")
    ax.contour(x, y, f(x, y), levels=[0.15, 0.6, 1.3, 2.3, 3.6, 5.2], colors="#a9c9f3", linewidths=1.3)
    for p in ((1.5, 0.6), (-1.0, 0.9), (-1.3, -0.75), (0.9, -1.1), (2.2, -0.2)): g = np.array([p[0] + 0.4 * p[1], 2 * p[1] + 0.4 * p[0]]); arrow(ax, p, np.array(p) + 0.42 * g, ORANGE); ax.scatter(*p, color=INK, s=16, zorder=5)
    ax.set_xlim(-3, 3.5); ax.set_ylim(-2.2, 2.2); ax.set_xlabel("$x_1$"); ax.set_ylabel("$x_2$"); return fig


def difference_step():
    f = lambda t: np.exp(np.sin(2 * t)); d = 2 * np.cos(2.0) * np.exp(np.sin(2.0)); h = np.logspace(-13, -1, 121); fig, ax = plt.subplots(figsize=(6.6, 3.9)); ax.set_xscale("log"); ax.set_yscale("log"); ax.minorticks_off()
    ax.plot(h, np.abs((f(1 + h) - f(1)) / h - d) + 1e-16, color=ORANGE, lw=1.6); ax.plot(h, np.abs((f(1 + h) - f(1 - h)) / 2 / h - d) + 1e-16, color=BLUE, lw=1.6)
    ax.set_xlabel("step h"); ax.set_ylabel("error of the derivative"); ax.set_ylim(1e-13, 10); label(ax, (2e-6, 3e-4), "one-sided"); label(ax, (7e-4, 1.5e-10), "central"); label(ax, (1.5e-13, 3e-7), "rounding"); return fig


def computation_graph():
    fig, ax = plt.subplots(figsize=(8.6, 3.4)); ax.set_axis_off(); ax.set_xlim(-0.6, 8.6); ax.set_ylim(-0.7, 2.75)
    N = {"$x_1 = 2$": (0, 2, "10"), "$x_2 = 3$": (0, 0, "4"), "$a = x_1 x_2 = 6$": (3, 1, "2"), "$b = a + x_1 = 8$": (5.4, 2, "1"), "$f = b + a = 14$": (7.9, 1, "1")}
    E = [(0, 2, "3"), (1, 2, "2"), (0, 3, "1"), (2, 3, "1"), (3, 4, "1"), (2, 4, "1")]; K = list(N); w = [0.55, 0.55, 0.85, 0.9, 0.9]
    for i, j, l in E:
        p, q = np.array(N[K[i]][:2], float), np.array(N[K[j]][:2], float); p[0] += w[i]; q[0] -= w[j]; ax.annotate("", q, p, arrowprops=dict(arrowstyle="-|>", color="#9a9a9a", lw=1.4, shrinkA=2, shrinkB=2)); m = p + 0.5 * (q - p); ax.text(*m, l, ha="center", va="center", color=MUTED, bbox=dict(fc="white", ec="none", pad=1.5))
    for k, (x, y, g) in N.items(): ax.text(x, y, k, ha="center", va="center", bbox=dict(boxstyle="round,pad=0.45", fc="#e4f0fe", ec=BLUE, lw=1.2)); ax.text(x, y - 0.5, f"gradient {g}", ha="center", va="center", fontsize=10.5)
    return fig


def convex_chord():
    x = np.linspace(-2.2, 2.4, 300); fig, axes = plt.subplots(1, 2, figsize=(9.2, 3.7)); c = lambda x: 0.6 * x ** 2 + 0.3 * x; n = lambda x: 0.35 * x ** 4 - 1.3 * x ** 2 + 0.3 * x + 2
    for ax, f, a, b, T in ((axes[0], c, -1.6, 1.7, "convex"), (axes[1], n, -1.35, 1.45, "not convex")):
        ax.plot(x, f(x), color=BLUE, lw=2.2); ax.plot([a, b], [f(a), f(b)], color=ORANGE, lw=2); ax.scatter([a, b], [f(a), f(b)], color=ORANGE, s=36, zorder=5); ax.set_title(T); ax.set_ylim(-0.6, 4); ax.set_xlabel("x")
    return fig


def tangent_below():
    x = np.linspace(-2.2, 2.4, 300); f = lambda x: 0.6 * x ** 2 + 0.3 * x + 0.4; fig, ax = plt.subplots(figsize=(6.0, 3.9)); ax.plot(x, f(x), color=BLUE, lw=2.2)
    for a in (-1.3, 0.3, 1.5): ax.plot(x, f(a) + (1.2 * a + 0.3) * (x - a), color=ORANGE, lw=1.4); ax.scatter(a, f(a), color=INK, s=30, zorder=5)
    ax.set_ylim(-1.6, 4); ax.set_xlabel("x"); label(ax, (-1.35, 2.6), "function"); label(ax, (0.75, -1.05), "tangents"); return fig


def three_losses():
    m = np.linspace(-2.5, 3, 400); fig, ax = plt.subplots(figsize=(6.6, 3.9)); ax.plot(m, np.maximum(0, 1 - m), color=ORANGE, lw=2.2); ax.plot(m, np.logaddexp(0, -m) / np.log(2), color=BLUE, lw=2.2); ax.plot([-2.5, 0, 0, 3], [1, 1, 0, 0], color=MUTED, lw=2)
    ax.set_xlabel("margin"); ax.set_ylabel("loss"); label(ax, (-2.35, 2.45), "hinge"); label(ax, (-1.25, 2.55), "logistic"); label(ax, (-2.4, 0.75), "error count"); ax.set_ylim(-0.1, 4); return fig


def subgradients():
    x = np.linspace(-2, 2, 200); fig, ax = plt.subplots(figsize=(6.0, 3.6))
    for g in (-0.6, -0.2, 0.3, 0.7): ax.plot(x, g * x, color="#f7b48f", lw=1.4)
    ax.plot(x, np.abs(x), color=BLUE, lw=2.4); ax.scatter(0, 0, color=INK, s=34, zorder=5); ax.set_ylim(-1.2, 2); ax.set_xlabel("x"); label(ax, (-1.95, 1.35), "$|x|$"); label(ax, (0.95, -0.95), "lines below the graph"); return fig


FIGS = {f.__name__.replace("_", "-"): f for f in (point_direction, dot_sign, projection, unit_balls, shrinkage, mahalanobis,
        distance_concentration, skewed_basis, gram_schmidt, grid_map, order_matters, null_and_row_space, conditioning_lines, least_squares_plane, householder, eigen_directions, rayleigh_quotient, power_iteration, repeated_maps, two_group_graph, svd_steps, low_rank_image, spectral_filters, pca_axes, scree, rings_kernel_pca, quadratic_shapes, critical_points, ellipse_axes, gaussian_conditioning, covariance_eigenvalues, gradient_contours, difference_step, computation_graph, convex_chord, tangent_below, three_losses, subgradients)}

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name in sys.argv[1:] or FIGS:
        fig = FIGS[name](); fig.tight_layout(); fig.savefig(OUT / f"{name}.png", dpi=160, facecolor="white"); plt.close(fig); print(name)
