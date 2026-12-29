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
    N = {"$x_1 = 2$": (0, 2, "7"), "$x_2 = 3$": (0, 0, "4"), "$a = x_1 x_2 = 6$": (3, 1, "2"), "$b = a + x_1 = 8$": (5.4, 2, "1"), "$f = b + a = 14$": (7.9, 1, "1")}
    E = [(0, 2, "3"), (1, 2, "2"), (0, 3, "1"), (2, 3, "1"), (3, 4, "1"), (2, 4, "1")]; K = list(N); w = [0.36, 0.36, 0.62, 0.68, 0.68]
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
    ax.plot(x, np.abs(x), color=BLUE, lw=2.4); ax.scatter(0, 0, color=INK, s=34, zorder=5); ax.set_ylim(-1.2, 2); ax.set_xlabel("x"); label(ax, (-1.95, 1.35), "$|x|$"); label(ax, (-0.52, -1.0), "lines below the graph"); return fig


def soft_threshold():
    z = np.linspace(-3, 3, 301); fig, ax = plt.subplots(figsize=(5.8, 4.0)); ax.plot(z, z, color=MUTED, lw=1.4, ls=(0, (4, 3))); ax.plot(z, np.sign(z) * np.maximum(np.abs(z) - 1, 0), color=BLUE, lw=2.4)
    ax.set_xlabel("$z$"); ax.set_ylabel("$S_1(z)$"); label(ax, (0.55, 1.75), "no penalty"); label(ax, (1.75, 0.45), "soft threshold"); return fig


def lasso_path():
    from sklearn.linear_model import lasso_path as path
    rng = np.random.default_rng(5); X = rng.standard_normal((100, 20)); w = np.zeros(20); w[:5] = [2, -1.5, 1, .8, -.5]; y = X @ w + .3 * rng.standard_normal(100); a, c, _ = path(X, y, alphas=np.geomspace(3, .002, 120), tol=1e-9, max_iter=100000)
    fig, ax = plt.subplots(figsize=(6.6, 4.0)); ax.set_xscale("log"); ax.minorticks_off()
    for j in range(5, 20): ax.plot(a, c[j], color="#b5b5b5", lw=1.1)
    for j in range(5): ax.plot(a, c[j], color=BLUE, lw=2)
    ax.set_xlabel("penalty strength $\\lambda$"); ax.set_ylabel("weight"); label(ax, (0.0022, 0.24), "15 irrelevant features"); label(ax, (0.02, 1.62), "5 relevant features"); return fig


def step_sizes():
    fig, axes = plt.subplots(1, 3, figsize=(10.2, 3.4)); f = lambda x: 0.5 * x ** 2; g = np.linspace(-2.6, 2.6, 200)
    for ax, e, T in zip(axes, (0.2, 1.7, 2.12), ("$\\eta = 0.2$", "$\\eta = 1.7$", "$\\eta = 2.12$")):
        x = [2.0 if e < 2 else 1.3]
        for _ in range(7 if e < 2 else 5): x.append(x[-1] * (1 - e))
        x = np.array(x); ax.plot(g, f(g), color="#a9c9f3", lw=2); ax.plot(x, f(x), "o-", color=ORANGE, lw=1.3, ms=5); ax.scatter(x[0], f(x[0]), color=INK, s=36, zorder=6); ax.set_title(T); ax.set_xlabel("x"); ax.set_ylim(-0.2, 3.3)
    return fig


def descent_paths():
    H = np.array([1.0, 12.0]); x, y = np.meshgrid(np.linspace(-1, 6.6, 300), np.linspace(-1.5, 1.5, 200)); fig, axes = plt.subplots(2, 1, figsize=(7.4, 5.6), sharex=True)
    for ax, e, T in zip(axes, (0.03, 0.15), ("step size 0.03", "step size 0.15")):
        ax.grid(False); ax.contour(x, y, 0.5 * (H[0] * x ** 2 + H[1] * y ** 2), levels=[0.3, 1.2, 3, 6, 10, 15, 21], colors="#a9c9f3", linewidths=1.2); p = [np.array([6.0, 1.2])]
        for _ in range(25): p.append(p[-1] * (1 - e * H))
        p = np.array(p); ax.plot(*p.T, "o-", color=ORANGE, lw=1.3, ms=3.8); ax.scatter(0, 0, color=INK, marker="x", s=40, zorder=5); ax.set_title(T); ax.set_ylabel("$x_2$")
    axes[1].set_xlabel("$x_1$"); return fig


def convergence_rates():
    k = np.arange(1, 601); fig, ax = plt.subplots(figsize=(6.6, 3.9)); ax.set_yscale("log"); ax.minorticks_off(); x = 1.0; q = []
    for _ in k: x -= x ** 3 / 3; q.append(x ** 4)
    ax.plot(k, q, color=MUTED, lw=2.2)
    for K, c in ((100, ORANGE), (10, BLUE)):
        lam = np.linspace(1, K, 20); X = np.ones(20); g = []
        for _ in k: X = X * (1 - lam / K); g.append(np.sum(lam * X ** 2) / lam.sum() + 1e-300)
        ax.plot(k, g, color=c, lw=2.2)
    ax.set_ylim(1e-12, 2); ax.set_xlabel("step"); ax.set_ylabel("remaining excess loss"); label(ax, (300, 6e-5), "$x^4$"); label(ax, (330, 2e-7), "$\\kappa = 100$"); label(ax, (75, 1e-9), "$\\kappa = 10$"); return fig


def _sgd_problem():
    rng = np.random.default_rng(0); N = 2000; A = rng.standard_normal((N, 2)) * [1.0, 2.0]; b = A @ [2.0, -1.0] + rng.standard_normal(N); return rng, A, b, np.linalg.lstsq(A, b, rcond=None)[0]


def noisy_descent():
    rng, A, b, s = _sgd_problem(); f = lambda w: np.mean((A @ w - b) ** 2) / 2; H = A.T @ A / len(b); u, v = np.meshgrid(np.linspace(-0.4, 2.8, 120), np.linspace(-1.9, 1.2, 120)); q = 0.5 * (H[0, 0] * (u - s[0]) ** 2 + 2 * H[0, 1] * (u - s[0]) * (v - s[1]) + H[1, 1] * (v - s[1]) ** 2)
    fig, axes = plt.subplots(1, 2, figsize=(9.6, 4.2), sharey=True)
    for ax, B, T in zip(axes, (len(b), 4), ("all examples", "4 examples per step")):
        w = np.array([0.0, 0.8]); p = [w]; ax.grid(False); ax.contour(u, v, q, levels=[0.05, 0.3, 0.8, 1.6, 2.8, 4.4], colors="#a9c9f3", linewidths=1.2)
        for _ in range(70): i = slice(None) if B == len(b) else rng.integers(0, len(b), B); w = w - 0.09 * A[i].T @ (A[i] @ w - b[i]) / len(b[i]); p.append(w)
        ax.plot(*np.array(p).T, "o-", color=ORANGE, lw=1.1, ms=3); ax.scatter(*s, color=INK, marker="x", s=46, zorder=6); ax.set_title(T); ax.set_xlabel("$w_1$")
    axes[0].set_ylabel("$w_2$"); return fig


def noise_floor():
    fig, ax = plt.subplots(figsize=(6.8, 4.0)); ax.set_yscale("log"); ax.minorticks_off(); d = 10; T = 3000; k = np.arange(T)
    for e, c in ((lambda t: 0.1, ORANGE), (lambda t: 0.02, BLUE), (lambda t: 0.1 / (1 + t / 100), AQUA)):
        rng = np.random.default_rng(0); x = np.ones((300, d)); g = []
        for t in k: g.append(0.5 * (x ** 2).sum(1).mean()); x = x - e(t) * (x + rng.standard_normal(x.shape) / 8 ** 0.5)
        ax.plot(k, g, color=c, lw=2)
    ax.set_xlabel("step"); ax.set_ylabel("excess loss"); label(ax, (1900, 4.6e-2), "constant 0.1"); label(ax, (1900, 8.3e-3), "constant 0.02"); label(ax, (1750, 1.2e-3), "decreasing"); return fig


def momentum_path():
    H = np.array([1.0, 25.0]); x, y = np.meshgrid(np.linspace(-1.6, 6.6, 300), np.linspace(-1.5, 1.5, 200)); fig, axes = plt.subplots(2, 1, figsize=(7.4, 5.6), sharex=True)
    for ax, b, T in zip(axes, (0.0, 0.7), ("gradient descent", "with momentum 0.7")):
        ax.grid(False); ax.contour(x, y, 0.5 * (H[0] * x ** 2 + H[1] * y ** 2), levels=[0.3, 1.2, 3, 6, 10, 15, 21, 30], colors="#a9c9f3", linewidths=1.2); w, v = np.array([6.0, 1.0]), np.zeros(2); p = [w]
        for _ in range(25): v = b * v + H * w; w = w - 0.05 * v; p.append(w)
        ax.plot(*np.array(p).T, "o-", color=ORANGE, lw=1.3, ms=3.8); ax.scatter(0, 0, color=INK, marker="x", s=40, zorder=5); ax.set_title(T); ax.set_ylabel("$x_2$")
    axes[1].set_xlabel("$x_1$"); return fig


def error_factors():
    lam = np.linspace(0.2, 104, 600); mu, L = 1, 100; e = 4 / (L ** .5 + mu ** .5) ** 2; b = ((L ** .5 - mu ** .5) / (L ** .5 + mu ** .5)) ** 2; m = [np.abs(np.roots([1, -(1 + b - e * l), b])).max() for l in lam]
    fig, ax = plt.subplots(figsize=(6.8, 3.9)); ax.plot(lam, np.abs(1 - 2 / 101 * lam), color=MUTED, lw=2.2); ax.plot(lam, m, color=BLUE, lw=2.2); ax.set_xlabel("curvature $\\lambda$"); ax.set_ylabel("error factor per step"); ax.set_ylim(0, 1.1)
    label(ax, (13, 0.55), "gradient descent"); label(ax, (40, 0.87), "momentum"); return fig


def adaptive_paths():
    f = lambda x, y: 0.5 * (0.3 * x ** 2 + 30 * y ** 2); g = lambda w: np.array([0.3 * w[0], 30 * w[1]]); x, y = np.meshgrid(np.linspace(-3.4, 0.7, 300), np.linspace(-1.2, 0.45, 200)); fig, ax = plt.subplots(figsize=(7.2, 4.0)); ax.grid(False)
    ax.contour(x, y, f(x, y), levels=[0.05, 0.3, 1, 2.5, 5, 9, 14, 20], colors="#cfe0f7", linewidths=1.2); s = np.array([-3.0, -1.0]); w = s.copy(); p = [w]
    for _ in range(60): w = w - 0.03 * g(w); p.append(w)
    ax.plot(*np.array(p).T, "o-", color=MUTED, lw=1.2, ms=3); w = s.copy(); m = v = 0; q = [w]
    for t in range(1, 61): d = g(w); m = .9 * m + .1 * d; v = .999 * v + .001 * d * d; w = w - 0.06 * (m / (1 - .9 ** t)) / np.sqrt(v / (1 - .999 ** t)); q.append(w)
    ax.plot(*np.array(q).T, "o-", color=ORANGE, lw=1.2, ms=3); ax.scatter(0, 0, color=INK, marker="x", s=40, zorder=5); label(ax, (-2.95, 0.13), "gradient descent"); label(ax, (-2.3, -0.55), "Adam"); ax.set_xlabel("$w_1$"); ax.set_ylabel("$w_2$"); return fig


def warmup_cosine():
    t = np.arange(1001); e = np.where(t < 100, t / 100, 0.5 * (1 + np.cos(np.pi * (t - 100) / 900))); fig, ax = plt.subplots(figsize=(6.4, 3.2)); ax.plot(t, e, color=BLUE, lw=2.2); ax.set_xlabel("step"); ax.set_ylabel("fraction of $\\eta_0$"); label(ax, (105, 0.35), "warm-up"); label(ax, (640, 0.62), "cosine decay"); return fig


def newton_step():
    f = lambda x: np.logaddexp(x, -x) - np.log(2) + 0.08 * x ** 2; g = lambda x: np.tanh(x) + 0.16 * x; h = lambda x: 1 - np.tanh(x) ** 2 + 0.16; a = -0.95; b = a - g(a) / h(a); x = np.linspace(-2, 2, 300)
    fig, ax = plt.subplots(figsize=(6.4, 4.0)); ax.plot(x, f(x), color=BLUE, lw=2.3); ax.plot(x, f(a) + g(a) * (x - a) + 0.5 * h(a) * (x - a) ** 2, color=ORANGE, lw=1.8); ax.scatter([a], [f(a)], color=INK, s=40, zorder=5); q = f(a) + g(a) * (b - a) + 0.5 * h(a) * (b - a) ** 2; ax.scatter([b], [f(b)], color=INK, s=40, zorder=5)
    ax.plot([b, b], [q, f(b)], color=MUTED, lw=1.2, ls=(0, (3, 3))); ax.set_ylim(-0.25, 1.5); ax.set_xlabel("x"); label(ax, (a - 0.42, f(a) - 0.12), "$x_0$"); label(ax, (b + 0.08, f(b) + 0.12), "$x_1$"); label(ax, (1.35, 1.35), "function"); label(ax, (1.12, -0.05), "parabola fitted at $x_0$"); return fig


def newton_divergence():
    fig, axes = plt.subplots(1, 2, figsize=(9.4, 3.7)); f = lambda x: np.logaddexp(x, -x) - np.log(2)
    for ax, s, n in zip(axes, (1.0, 1.15), (4, 3)):
        p = [s]
        for _ in range(n): p.append(p[-1] - np.tanh(p[-1]) * np.cosh(p[-1]) ** 2)
        p = np.array(p); m = max(1.5, np.abs(p).max() * 1.1); x = np.linspace(-m, m, 300); ax.plot(x, f(x), color="#a9c9f3", lw=2); ax.plot(p, f(p), "o-", color=ORANGE, lw=1.3, ms=5); ax.scatter(p[0], f(p[0]), color=INK, s=40, zorder=6); ax.set_title(f"start at {s}"); ax.set_xlabel("x")
    return fig


def conjugate_directions():
    A = np.array([[1.0, 0.0], [0, 9.0]]); t = 0.5; R = np.array([[np.cos(t), -np.sin(t)], [np.sin(t), np.cos(t)]]); A = R @ A @ R.T; x, y = np.meshgrid(np.linspace(-3.6, 3.2, 300), np.linspace(-3.0, 2.6, 300)); q = 0.5 * (A[0, 0] * x ** 2 + 2 * A[0, 1] * x * y + A[1, 1] * y ** 2); s = R @ np.array([-3.0, 0.4])
    fig, ax = plt.subplots(figsize=(6.6, 5.2)); ax.grid(False); ax.set_aspect("equal"); ax.contour(x, y, q, levels=[0.15, 0.7, 1.7, 3.2, 5.2, 8], colors="#a9c9f3", linewidths=1.2); w = s.copy(); p = [w]
    for _ in range(12): g = A @ w; w = w - (g @ g) / (g @ A @ g) * g; p.append(w)
    ax.plot(*np.array(p).T, "o-", color=MUTED, lw=1.3, ms=3.5); w = s.copy(); r = -A @ w; d = r; c = [w]
    for _ in range(2): a = (r @ r) / (d @ A @ d); w = w + a * d; n = r - a * A @ d; d = n + (n @ n) / (r @ r) * d; r = n; c.append(w)
    ax.plot(*np.array(c).T, "o-", color=ORANGE, lw=2.2, ms=6); label(ax, (-3.0, -0.42), "steepest descent"); label(ax, (-1.2, -1.45), "conjugate gradient"); ax.set_xlabel("$x_1$"); ax.set_ylabel("$x_2$"); return fig


def constraint_tangency():
    x, y = np.meshgrid(np.linspace(-0.5, 3.4, 300), np.linspace(-0.6, 2.6, 300)); f = lambda x, y: (x - 2) ** 2 + 2 * (y - 1.5) ** 2; fig, ax = plt.subplots(figsize=(6.4, 4.9)); ax.grid(False); ax.set_aspect("equal"); p = np.array([1.0, 1.0]); p = np.array([2 - 2 * 1.5 / 3, 1.5 - 1.5 / 3]); F = f(*p)
    ax.contour(x, y, f(x, y), levels=[F / 8, F / 2.6, F, F * 1.9, F * 3.2, F * 5], colors="#a9c9f3", linewidths=1.3); t = np.linspace(-0.5, 3.4, 2); ax.plot(t, 2 - t, color=INK, lw=2); ax.scatter(*p, color=INK, s=45, zorder=6)
    g = np.array([2 * (p[0] - 2), 4 * (p[1] - 1.5)]); arrow(ax, p, p - 0.36 * g, ORANGE); arrow(ax, p, p + 0.36 * g, BLUE); label(ax, (1.82, 1.74), "$-\\nabla f$"); label(ax, (-0.4, 0.42), "$-\\nu\\,\\nabla h$"); label(ax, (2.05, -0.3), "$h(x) = 0$"); ax.set_xlim(-0.5, 3.4); ax.set_ylim(-0.6, 2.6); ax.set_xlabel("$x_1$"); ax.set_ylabel("$x_2$"); return fig


def active_inactive():
    fig, axes = plt.subplots(1, 2, figsize=(9.4, 4.0)); x, y = np.meshgrid(np.linspace(-1.5, 2.5, 300), np.linspace(-1.5, 1.9, 300)); t = np.linspace(0, 2 * np.pi, 200)
    for ax, c, T in zip(axes, ((0.35, 0.25), (1.6, 0.9)), ("inactive constraint", "active constraint")):
        c = np.array(c); ax.grid(False); ax.set_aspect("equal"); ax.fill(np.cos(t), np.sin(t), color="#eef4fc"); ax.plot(np.cos(t), np.sin(t), color=INK, lw=1.8); ax.contour(x, y, (x - c[0]) ** 2 + (y - c[1]) ** 2, levels=[0.08, 0.35, (np.linalg.norm(c) - 1) ** 2 if np.linalg.norm(c) > 1 else 0.8, 1.7, 3], colors="#a9c9f3", linewidths=1.2) if np.linalg.norm(c) < 1 else ax.contour(x, y, (x - c[0]) ** 2 + (y - c[1]) ** 2, levels=[0.15, (np.linalg.norm(c) - 1) ** 2, 1.7, 3, 4.6], colors="#a9c9f3", linewidths=1.2)
        s = c / max(1, np.linalg.norm(c)); ax.scatter(*s, color=ORANGE, s=60, zorder=6); ax.scatter(*c, color=INK, marker="x", s=46, zorder=6); ax.set_title(T); ax.set_xlim(-1.5, 2.5); ax.set_ylim(-1.5, 1.9)
    return fig


def water_filling():
    N = np.array([0.5, 1.4, 0.8, 2.6, 1.9]); L = 2.1; fig, ax = plt.subplots(figsize=(6.4, 3.7)); ax.grid(False); k = np.arange(5); ax.bar(k, N, width=0.96, color="#cfcfcf"); ax.bar(k, np.maximum(L - N, 0), bottom=N, width=0.96, color=BLUE); ax.plot([-0.5, 4.5], [L, L], color=INK, lw=1.4, ls=(0, (4, 3))); ax.set_xticks(k, [str(i) for i in k + 1]); ax.set_xlabel("channel"); ax.set_ylabel("noise and power"); ax.set_ylim(0, 3)
    ax.text(0, 0.22, "noise", ha="center", color=INK); ax.text(0, 1.2, "power", ha="center", color="white"); label(ax, (3.6, 2.2), "level"); return fig


def dual_function():
    l = np.linspace(0, 4.2, 200); fig, axes = plt.subplots(1, 2, figsize=(9.6, 3.8)); ax = axes[0]; x = np.linspace(-0.8, 2.4, 200)
    ax.axvspan(1, 2.4, color="#eef4fc", zorder=0); ax.plot(x, x ** 2, color=BLUE, lw=2.3)
    for m, c in ((1, "#f7b48f"), (2, ORANGE), (3, "#f7b48f")): ax.plot(x, x ** 2 + m * (1 - x), color=c, lw=1.6); ax.scatter(m / 2, m - m * m / 4, color=c, s=28, zorder=5)
    ax.set_ylim(-0.3, 4); ax.set_xlabel("$x$"); ax.set_title("Lagrangian for $\\lambda = 1, 2, 3$"); label(ax, (1.5, 3.2), "$x^2$"); ax = axes[1]; ax.plot(l, l - l * l / 4, color=ORANGE, lw=2.3); ax.axhline(1, color=BLUE, lw=1.6, ls=(0, (4, 3))); ax.scatter(2, 1, color=INK, s=40, zorder=5); ax.set_xlabel("$\\lambda$"); ax.set_title("dual function"); ax.set_ylim(-0.3, 1.35); label(ax, (0.05, 1.08), "optimal value of the problem"); label(ax, (2.9, 0.45), "$q(\\lambda)$"); return fig


def svm_margin():
    from sklearn.svm import SVC
    rng = np.random.default_rng(3); X = np.r_[rng.normal([-1.2, 0], 0.8, (30, 2)), rng.normal([1.3, 0.5], 0.8, (30, 2))]; y = np.r_[-np.ones(30), np.ones(30)]; m = SVC(kernel="linear", C=1).fit(X, y); w, b = m.coef_[0], m.intercept_[0]; fig, ax = plt.subplots(figsize=(6.6, 4.6)); ax.grid(False); t = np.array([-2.6, 3.4])
    for v in (-1, 0, 1): ax.plot((v - b - w[1] * t) / w[0], t, color=INK if v == 0 else MUTED, lw=1.8 if v == 0 else 1.2, ls="-" if v == 0 else (0, (4, 3)))
    for s, c, k in ((-1, ORANGE, "o"), (1, BLUE, "s")): ax.scatter(*X[y == s].T, color=c, marker=k, s=30, zorder=4)
    ax.scatter(*X[m.support_].T, facecolors="none", edgecolors=INK, s=110, lw=1.3, zorder=5); ax.set_xlim(-3.4, 3.4); ax.set_ylim(-2.2, 2.8); ax.set_xlabel("$x_1$"); ax.set_ylabel("$x_2$"); return fig


def projections():
    fig, axes = plt.subplots(1, 3, figsize=(10.2, 3.6)); t = np.linspace(0, 2 * np.pi, 200); pts = np.array([[1.5, 0.9], [-0.7, 1.4], [1.0, -1.3]])
    P = [lambda v: v / max(1, np.linalg.norm(v)), lambda v: np.clip(v, -0.9, 0.9), lambda v: np.array([1, 0]) if v[0] - v[1] >= 1 else np.array([0, 1]) if v[1] - v[0] >= 1 else np.array([(1 + v[0] - v[1]) / 2, (1 - v[0] + v[1]) / 2])]
    for ax, p, T in zip(axes, P, ("ball", "box", "probability simplex")):
        ax.grid(False); ax.set_aspect("equal"); ax.set_xlim(-1.7, 1.9); ax.set_ylim(-1.7, 1.9); ax.set_title(T)
        if T == "ball": ax.fill(np.cos(t), np.sin(t), color="#d9e8fb")
        elif T == "box": ax.fill([-0.9, 0.9, 0.9, -0.9], [-0.9, -0.9, 0.9, 0.9], color="#d9e8fb")
        else: ax.plot([0, 1], [1, 0], color=BLUE, lw=3)
        for v in pts: q = p(v); ax.plot([v[0], q[0]], [v[1], q[1]], color=MUTED, lw=1.2, ls=(0, (3, 3))); ax.scatter(*v, color=INK, s=28, zorder=5); ax.scatter(*q, color=ORANGE, s=38, zorder=6)
    return fig


def proximal_convergence():
    rng = np.random.default_rng(0); n, d = 200, 500; X = rng.standard_normal((n, d)) @ (np.eye(d) + 0.5 * np.eye(d, k=1)); w = np.zeros(d); w[::50] = rng.choice([-2.0, 2.0], 10); y = X @ w + 0.5 * rng.standard_normal(n); lam = 0.15; L = np.linalg.norm(X, 2) ** 2 / n
    soft = lambda z, t: np.sign(z) * np.maximum(np.abs(z) - t, 0); obj = lambda w: 0.5 * np.mean((X @ w - y) ** 2) + lam * np.abs(w).sum(); H = []
    for acc in (False, True):
        w = z = np.zeros(d); t = 1.0; h = [obj(w)]
        for _ in range(1500): v = soft(z - X.T @ (X @ z - y) / n / L, lam / L); s = (1 + np.sqrt(1 + 4 * t * t)) / 2 if acc else 1.0; z = v + (t - 1) / s * (v - w); w, t = v, s; h.append(obj(w))
        H.append(np.array(h))
    best = min(h.min() for h in H); fig, ax = plt.subplots(figsize=(6.6, 3.8)); k = 160
    for h, c, T, p in zip(H, (MUTED, BLUE), ("proximal gradient", "with acceleration"), ((86, 4e-2), (18, 1e-6))): ax.semilogy(np.maximum(h[:k] - best, 1e-13), color=c, lw=2); label(ax, p, T)
    ax.set_xlabel("step"); ax.set_ylabel("distance to the optimal value"); ax.set_ylim(1e-9, 1e2); return fig


def central_path():
    c = np.array([-1.0, -2.0]); A = np.array([[1.0, 1], [1, 3], [-1, 0], [0, -1]]); b = np.array([4.0, 6, 0, 0]); x = np.array([0.5, 0.5]); P = []
    for t in np.geomspace(0.05, 1e4, 90):
        phi = lambda x: t * c @ x - np.log(b - A @ x).sum() if np.all(b > A @ x) else np.inf
        for _ in range(60):
            s = b - A @ x; g = t * c + A.T @ (1 / s); p = -np.linalg.solve((A.T / s ** 2) @ A, g); a = 1.0
            if -g @ p < 1e-10: break
            while phi(x + a * p) > phi(x) + 1e-4 * a * g @ p: a /= 2
            x = x + a * p
        P.append((t, x.copy()))
    fig, ax = plt.subplots(figsize=(6.8, 3.7)); ax.grid(False); ax.set_aspect("equal"); ax.fill([0, 4, 3, 0], [0, 0, 1, 2], color="#eef4fc"); ax.plot([0, 4, 3, 0, 0], [0, 0, 1, 2, 0], color=INK, lw=1.8); q = np.array([p for _, p in P]); ax.plot(*q.T, color=BLUE, lw=2.2)
    for t in (0.05, 1, 10): i = np.argmin([abs(np.log(s / t)) for s, _ in P]); ax.scatter(*P[i][1], color=BLUE, s=36, zorder=5); label(ax, P[i][1] + np.array([-0.1, -0.27]), f"$t = {t}$")
    ax.scatter(3, 1, color=ORANGE, s=60, zorder=6); label(ax, (3.1, 1.1), "solution"); ax.set_xlim(-0.2, 4.3); ax.set_ylim(-0.2, 2.2); ax.set_xlabel("$x_1$"); ax.set_ylabel("$x_2$"); return fig


def float_spacing():
    v = sorted({(1 + m / 8) * 2.0 ** e for e in range(-2, 4) for m in range(8)}); fig, ax = plt.subplots(figsize=(8.6, 1.7)); ax.grid(False); ax.vlines(v, 0, 0.5, color=BLUE, lw=1.4); ax.plot([0, 16], [0, 0], color=INK, lw=1.2); ax.set_xlim(-0.2, 16); ax.set_ylim(-0.05, 0.62); ax.set_yticks([]); ax.spines["left"].set_visible(False); ax.set_xticks([0, 1, 2, 4, 8, 16]); return fig


def cancellation():
    x = np.geomspace(1e-9, 1, 500); a = 2 * np.sin(x / 2) ** 2 / x ** 2; e = np.abs((1 - np.cos(x)) / x ** 2 - a) / a; fig, ax = plt.subplots(figsize=(6.6, 3.8)); ax.loglog(x, np.maximum(e, 1e-17), color=ORANGE, lw=1.2); ax.set_xlabel("$x$"); ax.set_ylabel("relative error"); ax.axhline(2.2e-16, color=BLUE, lw=1.6, ls=(0, (4, 3))); label(ax, (2e-9, 1.5e-15), "machine epsilon"); ax.set_ylim(1e-17, 1e2); return fig


def number_formats():
    F = [("float64", -308, 308, 16), ("float32", -38, 38, 7), ("bfloat16", -38, 38, 2.4), ("float16", -4.2, 4.8, 3.3)]; fig, axes = plt.subplots(1, 2, figsize=(9.4, 2.9)); n = [f[0] for f in F][::-1]
    axes[0].barh(n, [min(f[2], 60) - max(f[1], -60) for f in F][::-1], left=[max(f[1], -60) for f in F][::-1], color=BLUE, height=0.55); axes[0].set_xlim(-60, 60); axes[0].set_xticks([-60, -38, -4, 5, 38, 60], ["$10^{-60}$", "$10^{-38}$", "", "", "$10^{38}$", "$10^{60}$"]); axes[0].set_title("range"); axes[1].barh(n, [f[3] for f in F][::-1], color=ORANGE, height=0.55); axes[1].set_title("decimal digits"); axes[1].set_xlim(0, 17); axes[0].text(8, 0, "$10^{-5}$ to $10^5$", va="center", color=INK); axes[0].text(0, 3, "to $10^{\\pm 308}$", ha="center", va="center", color="white")
    for ax in axes: ax.grid(axis="y", visible=False)
    return fig


def naive_loss():
    z = np.linspace(-60, 60, 1201)
    with np.errstate(all="ignore"): p = 1 / (1 + np.exp(-z)); n = -np.log(1 - p)
    s = np.logaddexp(0, z); fig, ax = plt.subplots(figsize=(6.6, 3.8)); ax.plot(z, s, color="#a9c9f3", lw=5); n[~np.isfinite(n)] = np.nan; ax.plot(z, n, color=ORANGE, lw=1.7); i = np.where(np.isfinite(n))[0][-1]; ax.scatter(z[i], n[i], color=ORANGE, s=40, zorder=6); label(ax, (-22, 40), "naive formula ends here"); label(ax, (24, 14), "stable formula"); ax.set_xlabel("logit $z$, true class 0"); ax.set_ylabel("loss"); return fig


FIGS = {f.__name__.replace("_", "-"): f for f in (point_direction, dot_sign, projection, unit_balls, shrinkage, mahalanobis,
        distance_concentration, skewed_basis, gram_schmidt, grid_map, order_matters, null_and_row_space, conditioning_lines, least_squares_plane, householder, eigen_directions, rayleigh_quotient, power_iteration, repeated_maps, two_group_graph, svd_steps, low_rank_image, spectral_filters, pca_axes, scree, rings_kernel_pca, quadratic_shapes, critical_points, ellipse_axes, gaussian_conditioning, covariance_eigenvalues, gradient_contours, difference_step, computation_graph, convex_chord, tangent_below, three_losses, subgradients, soft_threshold, lasso_path, step_sizes, descent_paths, convergence_rates, noisy_descent, noise_floor, momentum_path, error_factors, adaptive_paths, warmup_cosine, newton_step, newton_divergence, conjugate_directions, constraint_tangency, active_inactive, water_filling, dual_function, svm_margin, projections, proximal_convergence, central_path, float_spacing, cancellation, number_formats, naive_loss)}

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name in sys.argv[1:] or FIGS:
        fig = FIGS[name](); fig.tight_layout(); fig.savefig(OUT / f"{name}.png", dpi=160, facecolor="white"); plt.close(fig); print(name)
