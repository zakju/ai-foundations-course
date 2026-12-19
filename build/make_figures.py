#!/usr/bin/env python3
"""Draw every lesson diagram into lessons/images/ as SVG.

Usage:
    python build/make_figures.py            # all figures
    python build/make_figures.py clt bayes  # only these (names without .svg)

Figures are drawn with fixed random seeds and a fixed SVG hash salt, so a rebuild
changes a file only when its drawing code changes. Edit this script, not the SVGs.
"""
import math
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.patches import Circle, FancyArrowPatch, FancyBboxPatch  # noqa: E402

OUT = Path(__file__).resolve().parent.parent / "lessons" / "images"

BLUE, RED, GREEN, GREY, ORANGE = "#2471a3", "#c0392b", "#1e8449", "#7f8c8d", "#d68910"
plt.rcParams.update({
    "svg.hashsalt": "ai-foundations",
    "svg.fonttype": "none",
    "font.family": "sans-serif",
    "font.size": 11,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.titlesize": 12,
    "figure.dpi": 100,
})
FIGURES = {}


def figure(fn):
    FIGURES[fn.__name__.replace("_", "-")] = fn
    return fn


def save(fig, name):
    OUT.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT / f"{name}.svg", bbox_inches="tight", metadata={"Date": None})
    plt.close(fig)


def normal_pdf(x, mu=0.0, sigma=1.0):
    return np.exp(-0.5 * ((x - mu) / sigma) ** 2) / (sigma * math.sqrt(2 * math.pi))


def beta_pdf(x, a, b):
    return x ** (a - 1) * (1 - x) ** (b - 1) / (math.gamma(a) * math.gamma(b) / math.gamma(a + b))


# ---------------------------------------------------------------- Part 1

@figure
def inclusion_exclusion():
    fig, ax = plt.subplots(figsize=(6.4, 3.2))
    ax.add_patch(Circle((-0.55, 0), 1, fc=BLUE, alpha=0.25, ec=BLUE, lw=2))
    ax.add_patch(Circle((0.55, 0), 1, fc=RED, alpha=0.25, ec=RED, lw=2))
    ax.text(-1.05, 0, "A", fontsize=20, ha="center", va="center", color=BLUE, weight="bold")
    ax.text(1.05, 0, "B", fontsize=20, ha="center", va="center", color=RED, weight="bold")
    ax.text(0, 0, "A∩B", fontsize=13, ha="center", va="center")
    ax.text(0, -1.35, "P(A∪B) = P(A) + P(B) − P(A∩B)", ha="center", fontsize=13)
    ax.text(0, 1.2, "Adding P(A) and P(B) counts the overlap twice", ha="center", color=GREY)
    ax.set_xlim(-2, 2), ax.set_ylim(-1.6, 1.45), ax.set_aspect("equal"), ax.axis("off")
    save(fig, "inclusion-exclusion")


def _box(ax, x, y, text, color, w=2.3, h=0.62):
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="round,pad=0.05",
                                fc="white", ec=color, lw=2))
    ax.text(x, y, text, ha="center", va="center", fontsize=10.5)


def _arrow(ax, a, b, label=None, color=GREY):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle="-|>", mutation_scale=12, color=color, lw=1.4))
    if label:
        ax.text((a[0] + b[0]) / 2 + 0.08, (a[1] + b[1]) / 2 + 0.12, label, fontsize=9.5, color=color)


@figure
def bayes_alert_tree():
    fig, ax = plt.subplots(figsize=(9.6, 4.4))
    _box(ax, 0, 2, "10,000 connections", GREY)
    _box(ax, 3.4, 3.1, "10 attacks\n(0.1%)", RED)
    _box(ax, 3.4, 0.9, "9,990 normal\n(99.9%)", BLUE)
    _box(ax, 7.6, 3.6, "≈10 alerts (true)", RED)
    _box(ax, 7.6, 2.6, "≈0 missed", GREY)
    _box(ax, 7.6, 1.4, "≈100 alerts (false)", ORANGE)
    _box(ax, 7.6, 0.4, "≈9,890 quiet", GREY)
    _arrow(ax, (1.2, 2.2), (2.2, 3.0))
    _arrow(ax, (1.2, 1.8), (2.2, 1.0))
    _arrow(ax, (4.6, 3.25), (6.4, 3.6))
    _arrow(ax, (4.6, 2.95), (6.4, 2.6))
    _arrow(ax, (4.6, 1.05), (6.4, 1.4))
    _arrow(ax, (4.6, 0.75), (6.4, 0.4))
    ax.text(5.5, 3.62, "detects 99%", color=RED, fontsize=9.5, ha="center", rotation=10)
    ax.text(5.5, 1.43, "false alarm 1%", color=ORANGE, fontsize=9.5, ha="center", rotation=10)
    ax.text(9.1, 2.5, "P(attack | alert)\n= 10 ÷ (10 + 100)\n≈ 9%", fontsize=12, va="center",
            bbox=dict(fc="#fdf2e9", ec=ORANGE))
    ax.set_xlim(-1.3, 11.2), ax.set_ylim(-0.1, 4.1), ax.axis("off")
    save(fig, "bayes-alert-tree")


@figure
def pmf_cdf():
    s = np.arange(2, 13)
    p = np.array([6 - abs(7 - k) for k in s]) / 36
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(9, 3.2))
    a1.bar(s, p, color=BLUE, width=0.7)
    a1.set_title("PMF: P(X = x), sum of two dice")
    a1.set_xticks(s), a1.set_ylabel("probability")
    a1.annotate("P(X = 7) = 6/36", (7, 6 / 36), (9.2, 0.16), arrowprops=dict(arrowstyle="->"))
    a2.step(np.r_[1, s, 13], np.r_[0, np.cumsum(p), 1], where="post", color=RED, lw=2)
    a2.set_title("CDF: F(x) = P(X ≤ x)")
    a2.set_xticks(s), a2.set_ylim(0, 1.05)
    a2.annotate("F(7) = 21/36", (7, 21 / 36), (8.5, 0.35), arrowprops=dict(arrowstyle="->"))
    save(fig, "pmf-cdf")


@figure
def distributions():
    fig, axs = plt.subplots(2, 3, figsize=(10, 5.4))
    k = np.arange(0, 11)
    binom = [math.comb(10, i) * 0.3 ** i * 0.7 ** (10 - i) for i in k]
    axs[0, 0].bar(k, binom, color=BLUE, width=0.7)
    axs[0, 0].set_xticks(range(0, 11, 2))
    axs[0, 0].set_title("Binomial(n=10, p=0.3)\ncount of successes")
    g = np.arange(1, 11)
    axs[0, 1].bar(g, 0.3 * 0.7 ** (g - 1), color=BLUE, width=0.7)
    axs[0, 1].set_xticks(range(1, 11))
    axs[0, 1].set_title("Geometric(p=0.3)\ntrials until first success")
    pk = np.arange(0, 13)
    axs[0, 2].bar(pk, [math.exp(-4) * 4 ** i / math.factorial(i) for i in pk], color=BLUE, width=0.7)
    axs[0, 2].set_xticks(range(0, 13, 2))
    axs[0, 2].set_title("Poisson(λ=4)\nevents per time window")
    x = np.linspace(-0.5, 1.5, 400)
    axs[1, 0].fill_between(x, ((x >= 0) & (x <= 1)).astype(float), color=RED, alpha=0.3)
    axs[1, 0].plot(x, ((x >= 0) & (x <= 1)).astype(float), color=RED)
    axs[1, 0].set_title("Uniform(0, 1)\nevery value equally likely")
    x = np.linspace(0, 5, 400)
    axs[1, 1].fill_between(x, 1.5 * np.exp(-1.5 * x), color=RED, alpha=0.3)
    axs[1, 1].plot(x, 1.5 * np.exp(-1.5 * x), color=RED)
    axs[1, 1].set_title("Exponential(λ=1.5)\nwaiting time between events")
    x = np.linspace(-4, 4, 400)
    axs[1, 2].fill_between(x, normal_pdf(x), color=RED, alpha=0.3)
    axs[1, 2].plot(x, normal_pdf(x), color=RED)
    axs[1, 2].set_title("Normal(μ=0, σ=1)\nsums and averages")
    fig.text(0.0, 0.73, "discrete\n(PMF)", color=BLUE, weight="bold", ha="left")
    fig.text(0.0, 0.27, "continuous\n(PDF)", color=RED, weight="bold", ha="left")
    fig.tight_layout(rect=(0.09, 0, 1, 1))
    save(fig, "distributions")


@figure
def correlation():
    rng = np.random.default_rng(4)
    fig, axs = plt.subplots(1, 4, figsize=(11, 2.9), sharey=True)
    x = rng.normal(size=200)
    for ax, r in zip(axs[:3], (-0.8, 0.0, 0.8)):
        y = r * x + math.sqrt(1 - r * r) * rng.normal(size=200)
        ax.scatter(x, y, s=8, color=BLUE, alpha=0.6)
        ax.set_title(f"ρ ≈ {np.corrcoef(x, y)[0, 1]:.1f}")
    y = x ** 2 - 1 + 0.2 * rng.normal(size=200)
    axs[3].scatter(x, y, s=8, color=RED, alpha=0.6)
    axs[3].set_title(f"ρ ≈ {abs(np.corrcoef(x, y)[0, 1]):.1f}, yet y depends on x")
    for ax in axs:
        ax.set_xticks([]), ax.set_yticks([])
    save(fig, "correlation")


@figure
def clt():
    rng = np.random.default_rng(1)
    fig, axs = plt.subplots(1, 4, figsize=(11, 2.8), sharey=False)
    for ax, n in zip(axs, (1, 2, 10, 30)):
        means = rng.exponential(1.0, size=(20000, n)).mean(axis=1)
        ax.hist(means, bins=60, density=True, color=BLUE, alpha=0.6)
        x = np.linspace(max(0, 1 - 4 / math.sqrt(n)), 1 + 4 / math.sqrt(n), 300)
        if n > 1:
            ax.plot(x, normal_pdf(x, 1, 1 / math.sqrt(n)), color=RED, lw=2)
        ax.set_title(f"mean of n = {n}")
        ax.set_yticks([])
    axs[0].set_xlim(0, 6)
    fig.suptitle("Averages of exponential data (very skewed) look normal as n grows; red: N(μ, σ²/n)",
                 y=1.05)
    save(fig, "clt")


@figure
def likelihood():
    p = np.linspace(0, 1, 400)
    L = p ** 7 * (1 - p) ** 3
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(9, 3.1))
    a1.plot(p, L, color=BLUE, lw=2)
    a1.axvline(0.7, color=RED, ls="--")
    a1.set_title("Likelihood L(p) = p⁷(1 − p)³\n7 heads in 10 flips")
    a1.set_xlabel("p"), a1.set_yticks([])
    a1.text(0.72, L.max() * 0.5, "p̂ = 0.7", color=RED)
    a2.plot(p[1:-1], np.log(L[1:-1]), color=GREEN, lw=2)
    a2.axvline(0.7, color=RED, ls="--")
    a2.set_ylim(-20, 0)
    a2.set_title("Log-likelihood: same peak,\nsums instead of products")
    a2.set_xlabel("p")
    save(fig, "likelihood")


@figure
def p_value():
    x = np.linspace(-4, 4, 500)
    fig, ax = plt.subplots(figsize=(7.5, 3.2))
    ax.plot(x, normal_pdf(x), color=BLUE, lw=2)
    for side in (1, -1):
        m = side * x >= 1.96
        ax.fill_between(x[m], normal_pdf(x[m]), color=ORANGE, alpha=0.35)
    for side in (1, -1):
        m = side * x >= 2.3
        ax.fill_between(x[m], normal_pdf(x[m]), color=RED, alpha=0.6)
    ax.axvline(2.3, color=RED)
    ax.text(2.35, 0.2, "observed z = 2.3", color=RED)
    ax.text(-3.9, 0.13, "rejection region\n|z| > 1.96 (α = 0.05)", color=ORANGE)
    ax.annotate("two-sided p-value\n= 2 × P(Z ≥ 2.3) ≈ 0.021", (2.6, 0.01), (2.7, 0.1),
                arrowprops=dict(arrowstyle="->", color=RED), color=RED)
    ax.set_title("Null distribution of the test statistic (H₀ true)")
    ax.set_yticks([])
    save(fig, "p-value")


@figure
def ci_coverage():
    rng = np.random.default_rng(7)
    mu, sigma, n = 10.0, 2.0, 25
    fig, ax = plt.subplots(figsize=(7.5, 3.6))
    for i in range(25):
        xbar = rng.normal(mu, sigma, n).mean()
        h = 1.96 * sigma / math.sqrt(n)
        hit = xbar - h <= mu <= xbar + h
        ax.plot([xbar - h, xbar + h], [i, i], color=BLUE if hit else RED, lw=2)
        ax.plot(xbar, i, "o", color=BLUE if hit else RED, ms=3)
    ax.axvline(mu, color=GREY, ls="--")
    ax.text(mu + 0.03, -1.2, "true μ", color=GREY)
    ax.set_yticks([]), ax.set_xlabel("x̄ ± 1.96·σ/√n")
    ax.set_title("25 samples, 25 intervals: about 95% catch μ (red ones miss)")
    save(fig, "ci-coverage")


@figure
def beta_update():
    p = np.linspace(0.001, 0.999, 400)
    fig, ax = plt.subplots(figsize=(7.5, 3.2))
    ax.plot(p, beta_pdf(p, 2, 2), color=GREY, lw=2, label="prior Beta(2, 2)")
    ax.plot(p, beta_pdf(p, 9, 5), color=BLUE, lw=2, label="after 7 of 10: Beta(9, 5)")
    ax.plot(p, beta_pdf(p, 72, 32), color=RED, lw=2, label="after 70 of 100: Beta(72, 32)")
    ax.set_xlabel("p"), ax.set_yticks([])
    ax.set_title("Bayesian updating: more data, narrower posterior")
    ax.legend(frameon=False)
    save(fig, "beta-update")

# ---------------------------------------------------------------- Part 2

def _vec(ax, v, origin=(0, 0), color=BLUE, label=None, offset=(0.08, 0.08), lw=2.2):
    ax.add_patch(FancyArrowPatch(origin, (origin[0] + v[0], origin[1] + v[1]), arrowstyle="-|>",
                                 mutation_scale=14, color=color, lw=lw))
    if label:
        ax.text(origin[0] + v[0] + offset[0], origin[1] + v[1] + offset[1], label, color=color, fontsize=12)


def _plane(ax, lim):
    ax.axhline(0, color="#ccc", lw=0.8), ax.axvline(0, color="#ccc", lw=0.8)
    ax.set_xlim(*lim[:2]), ax.set_ylim(*lim[2:]), ax.set_aspect("equal")
    for side in ("left", "bottom"):
        ax.spines[side].set_visible(False)
    ax.set_xticks([]), ax.set_yticks([])


@figure
def vectors_and_dot():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(9, 3.6))
    u, v = np.array([3, 1]), np.array([1, 2])
    _plane(a1, (-0.5, 4.8, -0.5, 3.6))
    _vec(a1, u, label="u"), _vec(a1, v, color=RED, label="v")
    _vec(a1, v, origin=u, color=RED, lw=1, offset=(0, 0))
    _vec(a1, u + v, color=GREEN, label="u + v")
    a1.set_title("Addition: tip to tail")
    _plane(a2, (-0.5, 4.2, -0.5, 3.2))
    a, b = np.array([3.5, 0.8]), np.array([1.6, 2.4])
    proj = (a @ b) / (a @ a) * a
    _vec(a2, a, label="a"), _vec(a2, b, color=RED, label="b")
    a2.plot([b[0], proj[0]], [b[1], proj[1]], ls="--", color=GREY)
    a2.plot(*zip((0, 0), proj), color=ORANGE, lw=5, alpha=0.5)
    ang = math.degrees(math.acos(a @ b / (np.linalg.norm(a) * np.linalg.norm(b))))
    a2.text(0.55, 0.32, f"θ ≈ {ang:.0f}°", fontsize=10)
    a2.text(1.0, -0.35, "a·b = ‖a‖‖b‖cos θ = ‖a‖ × (orange length)", color=ORANGE, fontsize=10)
    a2.set_title("Dot product: length × length × cos θ")
    save(fig, "vectors-and-dot")


@figure
def matrix_transform():
    A = np.array([[2, 1], [0.5, 1.5]])
    fig, axs = plt.subplots(1, 2, figsize=(9, 4))
    for ax, M, title in ((axs[0], np.eye(2), "before: unit grid, e₁ and e₂"),
                         (axs[1], A, "after A = [[2, 1], [0.5, 1.5]]")):
        _plane(ax, (-1, 4, -1, 3.5))
        for t in np.arange(-1, 4):
            p = M @ np.array([[t, t], [-1, 3]])
            q = M @ np.array([[-1, 3], [t, t]])
            ax.plot(p[0], p[1], color="#ddd", lw=0.8), ax.plot(q[0], q[1], color="#ddd", lw=0.8)
        sq = M @ np.array([[0, 1, 1, 0], [0, 0, 1, 1]])
        ax.fill(sq[0], sq[1], color=ORANGE, alpha=0.3)
        _vec(ax, M[:, 0], label="A e₁" if M is A else "e₁")
        _vec(ax, M[:, 1], color=RED, label="A e₂" if M is A else "e₂")
        ax.set_title(title)
    axs[1].text(0.9, -0.7, f"area scales by det A = {np.linalg.det(A):.1f}", color=ORANGE)
    fig.text(0.5, -0.02, "The columns of A are where the basis vectors land.", ha="center")
    save(fig, "matrix-transform")


def _eq(a, b, c):
    xs = "x" if a == 1 else f"{a}x"
    ys = ("y" if abs(b) == 1 else f"{abs(b)}y")
    return f"{xs} {'+' if b > 0 else '−'} {ys} = {c}"


@figure
def linear_systems():
    x = np.linspace(-1, 5, 10)
    fig, axs = plt.subplots(1, 3, figsize=(10, 3.2))
    cases = [
        ("one solution", [(1, 1, 4), (1, -1, 0)]),
        ("no solution (parallel)", [(1, 1, 4), (1, 1, 2)]),
        ("infinitely many (same line)", [(1, 1, 4), (2, 2, 8)]),
    ]
    for ax, (title, eqs) in zip(axs, cases):
        _plane(ax, (-1, 5, -1, 5))
        for (a, b, c), col, ls in zip(eqs, (BLUE, RED), ("-", "--")):
            ax.plot(x, (c - a * x) / b, color=col, lw=2.2, ls=ls, label=_eq(a, b, c))
        if title == "one solution":
            ax.plot(2, 2, "o", color=GREEN, ms=8)
        ax.legend(frameon=False, fontsize=9, loc="lower left")
        ax.set_title(title)
    save(fig, "linear-systems")


@figure
def span_and_rank():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(9, 3.6))
    _plane(a1, (-1, 4, -1, 3.5))
    a1.fill([-1, 4, 4, -1], [-1, -1, 3.5, 3.5], color=GREEN, alpha=0.08)
    _vec(a1, (2, 0.5), label="v₁"), _vec(a1, (0.5, 2), color=RED, label="v₂")
    a1.set_title("Independent: span is the whole plane\nrank 2")
    _plane(a2, (-1, 4, -1, 3.5))
    t = np.linspace(-0.5, 1.6, 10)
    a2.plot(2 * t, 1 * t, color=GREEN, lw=6, alpha=0.2)
    _vec(a2, (3, 1.5), color=RED, label="v₂ = 1.5 v₁", offset=(-1.5, 0.25))
    _vec(a2, (2, 1), label="v₁", offset=(0.1, -0.45), lw=3)
    a2.set_title("Dependent: span is only a line\nrank 1")
    save(fig, "span-and-rank")


@figure
def projection():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(10, 3.8))
    _plane(a1, (-0.5, 4.5, -0.5, 3.2))
    a, b = np.array([4, 1.2]), np.array([1.8, 2.6])
    p = (a @ b) / (a @ a) * a
    t = np.linspace(-0.1, 1.05, 2)
    a1.plot(a[0] * t, a[1] * t, color="#bbb", lw=1)
    _vec(a1, a, label="a"), _vec(a1, b, color=RED, label="b")
    _vec(a1, p, color=GREEN, label="p = proj of b", offset=(-0.3, -0.45))
    a1.plot([b[0], p[0]], [b[1], p[1]], color=ORANGE, lw=2, ls="--")
    a1.text((b[0] + p[0]) / 2 + 0.08, (b[1] + p[1]) / 2, "e = b − p ⊥ a", color=ORANGE)
    a1.set_title("Projection: closest point on the line")
    rng = np.random.default_rng(3)
    x = np.linspace(0, 10, 14)
    y = 1.0 + 0.6 * x + rng.normal(0, 1.0, x.size)
    X = np.c_[np.ones_like(x), x]
    w = np.linalg.lstsq(X, y, rcond=None)[0]
    a2.scatter(x, y, color=BLUE, zorder=3)
    a2.plot(x, X @ w, color=GREEN, lw=2, label=f"fit: y = {w[0]:.2f} + {w[1]:.2f}x")
    for xi, yi, fi in zip(x, y, X @ w):
        a2.plot([xi, xi], [yi, fi], color=ORANGE, lw=1)
    a2.legend(frameon=False, loc="upper left")
    a2.set_title("Least squares: minimize the sum of squared\nresiduals (orange)")
    save(fig, "projection")


@figure
def eigenvectors():
    A = np.array([[2, 1], [1, 2]])
    vals, vecs = np.linalg.eigh(A)
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(9.5, 4.2))
    th = np.linspace(0, 2 * np.pi, 16, endpoint=False)
    circle = np.c_[np.cos(th), np.sin(th)].T
    for ax, M, title in ((a1, np.eye(2), "unit vectors x"), (a2, A, "A x for A = [[2, 1], [1, 2]]")):
        _plane(ax, (-3.4, 3.4, -3.4, 3.4))
        out = M @ circle
        for k in range(circle.shape[1]):
            _vec(ax, out[:, k], color="#bbb", lw=1)
        for i, col in zip(range(2), (RED, BLUE)):
            v = M @ vecs[:, i]
            _vec(ax, v, color=col, lw=2.6)
            _vec(ax, -v, color=col, lw=2.6)
        ax.set_title(title)
    a2.text(1.4, 2.9, f"λ₁ = {vals[1]:.0f}: stretched ×3", color=BLUE, fontsize=10)
    a2.text(-3.3, 2.9, f"λ₂ = {vals[0]:.0f}: unchanged", color=RED, fontsize=10)
    fig.text(0.5, 0.0, "Most vectors turn. Eigenvectors (colored) stay on their own line and only scale by λ.",
             ha="center")
    save(fig, "eigenvectors")


@figure
def svd_steps():
    A = np.array([[3, 1], [1, 1.5]])
    U, S, Vt = np.linalg.svd(A)
    th = np.linspace(0, 2 * np.pi, 200)
    c = np.c_[np.cos(th), np.sin(th)].T
    steps = [(np.eye(2), "x on the unit circle"), (Vt, "Vᵀ: rotate"),
             (np.diag(S) @ Vt, "Σ: stretch by σ₁, σ₂"), (U @ np.diag(S) @ Vt, "U: rotate = A x")]
    fig, axs = plt.subplots(1, 4, figsize=(11, 3))
    for ax, (M, title) in zip(axs, steps):
        _plane(ax, (-3.6, 3.6, -3.6, 3.6))
        e = M @ c
        ax.plot(e[0], e[1], color=BLUE, lw=2)
        _vec(ax, M @ Vt[0], color=RED, lw=2), _vec(ax, M @ Vt[1], color=GREEN, lw=2)
        ax.set_title(title, fontsize=11)
    fig.suptitle(f"A = UΣVᵀ: every matrix is rotate, stretch, rotate (σ₁ = {S[0]:.2f}, σ₂ = {S[1]:.2f})", y=1.04)
    save(fig, "svd-steps")


@figure
def pca():
    rng = np.random.default_rng(5)
    X = rng.multivariate_normal([0, 0], [[3, 2.2], [2.2, 2.2]], 400)
    Xc = X - X.mean(axis=0)
    U, S, Vt = np.linalg.svd(Xc, full_matrices=False)
    var = S ** 2 / (len(X) - 1)
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(9.5, 3.8), gridspec_kw={"width_ratios": [1.4, 1]})
    a1.scatter(X[:, 0], X[:, 1], s=6, color=GREY, alpha=0.5)
    for k, col in zip(range(2), (RED, BLUE)):
        _vec(a1, 2 * math.sqrt(var[k]) * Vt[k], color=col, label=f"PC{k + 1}", lw=2.6,
             offset=(0.3, -0.5) if k == 0 else (0.15, 0.15))
    a1.set_aspect("equal"), a1.set_xticks([]), a1.set_yticks([])
    a1.set_title("Principal components: directions of most variance")
    a2.bar(["PC1", "PC2"], var / var.sum(), color=[RED, BLUE])
    a2.set_ylim(0, 1), a2.set_title("Share of variance explained")
    for i, f in enumerate(var / var.sum()):
        a2.text(i, f + 0.02, f"{f:.0%}", ha="center")
    save(fig, "pca")


# ---------------------------------------------------------------- Part 3

@figure
def gradient_contour():
    x = np.linspace(-3, 3, 200)
    X, Y = np.meshgrid(x, x)
    F = X ** 2 + 3 * Y ** 2
    fig, ax = plt.subplots(figsize=(6.2, 4.6))
    cs = ax.contour(X, Y, F, levels=[1, 3, 6, 10, 15, 21], colors=GREY, linewidths=1)
    ax.clabel(cs, fontsize=8)
    for px, py in [(2, 1), (-2, 0.5), (1, -1.5), (-1.2, -1.2), (2.5, -0.3)]:
        g = np.array([2 * px, 6 * py])
        g = 0.45 * g / np.linalg.norm(g)
        ax.add_patch(FancyArrowPatch((px, py), (px + g[0], py + g[1]), arrowstyle="-|>",
                                     mutation_scale=12, color=RED, lw=2))
        ax.add_patch(FancyArrowPatch((px, py), (px - g[0], py - g[1]), arrowstyle="-|>",
                                     mutation_scale=12, color=BLUE, lw=2))
    ax.set_aspect("equal"), ax.set_xlabel("x"), ax.set_ylabel("y")
    ax.set_title("f(x, y) = x² + 3y²: ∇f = (2x, 6y)\nred: gradient, uphill and ⊥ to the contour; blue: −∇f")
    save(fig, "gradient-contour")


@figure
def chain_rule_graph():
    fig, ax = plt.subplots(figsize=(9.6, 2.8))
    nodes = [(0, "x, w"), (2.6, "z = w·x + b"), (5.2, "ŷ = σ(z)"), (7.8, "L = loss(ŷ, y)")]
    for x0, t in nodes:
        _box(ax, x0, 1.2, t, BLUE, w=2.0)
    for (x0, _), (x1, _) in zip(nodes, nodes[1:]):
        _arrow(ax, (x0 + 1.05, 1.32), (x1 - 1.05, 1.32), color=GREY)
        ax.add_patch(FancyArrowPatch((x1 - 1.05, 1.0), (x0 + 1.05, 1.0), arrowstyle="-|>",
                                     mutation_scale=12, color=RED, lw=1.4))
    ax.text(3.9, 0.35, "backward: ∂L/∂w = ∂L/∂ŷ · ∂ŷ/∂z · ∂z/∂w", color=RED, ha="center", fontsize=11)
    ax.text(3.9, 2.05, "forward: compute values", color=GREY, ha="center", fontsize=11)
    ax.set_xlim(-1.2, 9), ax.set_ylim(0, 2.4), ax.axis("off")
    save(fig, "chain-rule-graph")


@figure
def learning_rates():
    fig, axs = plt.subplots(1, 3, figsize=(10.5, 3.2))
    for ax, (eta, title) in zip(axs, ((0.05, "η = 0.05: slow"), (0.3, "η = 0.3: good"), (1.05, "η = 1.05: diverges"))):
        xs = [2.8]
        for _ in range(8):
            xs.append(xs[-1] - eta * 2 * xs[-1])
        xs = np.array(xs)
        lim = max(3.2, np.abs(xs).max() * 1.08)
        x = np.linspace(-lim, lim, 200)
        ax.plot(x, x ** 2, color=GREY)
        ax.plot(xs, xs ** 2, "o-", color=RED if eta > 1 else BLUE, ms=4, lw=1)
        ax.set_title(title)
    fig.suptitle("Gradient descent on f(x) = x², 8 steps from x = 2.8", y=1.04)
    save(fig, "learning-rates")


@figure
def gd_path():
    x = np.linspace(-3, 3, 200)
    X, Y = np.meshgrid(x, np.linspace(-1.6, 1.6, 120))
    F = 0.5 * X ** 2 + 5 * Y ** 2
    fig, ax = plt.subplots(figsize=(7, 3.4))
    ax.contour(X, Y, F, levels=12, colors=GREY, linewidths=0.8)
    p = np.array([-2.8, 1.3])
    path = [p.copy()]
    for _ in range(25):
        p = p - 0.18 * np.array([p[0], 10 * p[1]])
        path.append(p.copy())
    path = np.array(path)
    ax.plot(path[:, 0], path[:, 1], "o-", color=RED, ms=3, lw=1.2)
    ax.plot(0, 0, "*", color=GREEN, ms=14)
    ax.set_aspect("equal"), ax.set_xticks([]), ax.set_yticks([])
    ax.set_title("Badly scaled features: steps zig-zag across the narrow valley\n(standardizing features makes the bowl round)")
    save(fig, "gd-path")


@figure
def sigmoid():
    z = np.linspace(-7, 7, 300)
    fig, ax = plt.subplots(figsize=(6.4, 3))
    ax.plot(z, 1 / (1 + np.exp(-z)), color=BLUE, lw=2.4)
    ax.axhline(0.5, color=GREY, ls=":"), ax.axvline(0, color=GREY, ls=":")
    ax.set_xlabel("z = w·x + b"), ax.set_ylabel("σ(z) = P(y = 1 | x)")
    ax.set_title("Logistic (sigmoid) function: any score → a probability")
    save(fig, "sigmoid")


# ---------------------------------------------------------------- intuition figures

@figure
def conditional_area():
    from matplotlib.patches import Rectangle
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(9.5, 3.4))
    for ax in (a1, a2):
        ax.set_xlim(0, 10), ax.set_ylim(0, 6), ax.set_aspect("equal"), ax.axis("off")
    a1.add_patch(Rectangle((0, 0), 10, 6, fc="#f4f6f7", ec=GREY, lw=1.5))
    a1.add_patch(Rectangle((5, 0), 5, 6, fc=BLUE, alpha=0.25, ec=BLUE, lw=2))
    a1.add_patch(Rectangle((3, 2), 5, 4, fc=RED, alpha=0.25, ec=RED, lw=2))
    a1.text(8.6, 0.5, "B", color=BLUE, fontsize=16, weight="bold")
    a1.text(3.3, 5.3, "A", color=RED, fontsize=16, weight="bold")
    a1.text(5.2, 2.3, "A∩B", fontsize=11)
    a1.set_title("Before: the whole space Ω\nP(A) = area of A ÷ area of Ω = 20/60 ≈ 0.33")
    a2.add_patch(Rectangle((0, 0), 10, 6, fc="white", ec="#ddd", lw=1, ls="--"))
    a2.add_patch(Rectangle((5, 0), 5, 6, fc=BLUE, alpha=0.25, ec=BLUE, lw=2))
    a2.add_patch(Rectangle((5, 2), 3, 4, fc=RED, alpha=0.45, ec=RED, lw=2))
    a2.text(5.2, 2.3, "A∩B", fontsize=11)
    a2.text(8.6, 0.5, "B", color=BLUE, fontsize=16, weight="bold")
    a2.text(0.4, 2.7, "ruled out\nonce B is\nknown", color=GREY, fontsize=10)
    a2.set_title("After learning B happened: B is the new Ω\nP(A | B) = area of A∩B ÷ area of B = 12/30 = 0.4")
    save(fig, "conditional-area")


@figure
def variance_spread():
    x = np.linspace(-8, 8, 400)
    fig, ax = plt.subplots(figsize=(7.5, 3))
    for s, col, lab in ((1, BLUE, "σ = 1 (Var 1)"), (3, RED, "σ = 3 (Var 9)")):
        ax.plot(x, normal_pdf(x, 0, s), color=col, lw=2.2, label=lab)
    ax.annotate("", (3, 0.03), (0, 0.03), arrowprops=dict(arrowstyle="<->", color=RED))
    ax.text(1.0, 0.045, "1σ", color=RED)
    ax.annotate("", (1, 0.27), (0, 0.27), arrowprops=dict(arrowstyle="<->", color=BLUE))
    ax.text(1.15, 0.26, "1σ", color=BLUE)
    ax.axvline(0, color=GREY, ls=":")
    ax.text(-3.2, 0.36, "same mean", color=GREY)
    ax.set_yticks([]), ax.legend(frameon=False)
    ax.set_title("Same expected value, different variance: variance measures spread")
    save(fig, "variance-spread")


@figure
def lln_running_mean():
    rng = np.random.default_rng(2)
    fig, ax = plt.subplots(figsize=(7.5, 3.2))
    n = np.arange(1, 1001)
    for i, col in enumerate((BLUE, RED, GREEN, ORANGE)):
        rolls = rng.integers(1, 7, 1000)
        ax.plot(n, np.cumsum(rolls) / n, color=col, lw=1.3, alpha=0.85)
    ax.plot(n, 3.5 + 1.71 * 2 / np.sqrt(n), color=GREY, ls="--", lw=1)
    ax.plot(n, 3.5 - 1.71 * 2 / np.sqrt(n), color=GREY, ls="--", lw=1)
    ax.axhline(3.5, color="black", lw=1)
    ax.set_xscale("log"), ax.set_ylim(1, 6)
    ax.set_xlabel("number of die rolls n (log scale)"), ax.set_ylabel("running average")
    ax.set_title("Four runs of die rolls: every running average settles at 3.5\n(dashed: ±2 standard errors, shrinking like 1/√n)")
    save(fig, "lln-running-mean")


@figure
def column_picture():
    fig, ax = plt.subplots(figsize=(5.6, 4.2))
    _plane(ax, (-0.5, 5.2, -0.5, 4.4))
    a1, a2 = np.array([2, 1]), np.array([1, 2])
    _vec(ax, a1, label="a₁ = (2, 1)", offset=(0.1, -0.35))
    _vec(ax, a2, color=RED, label="a₂ = (1, 2)", offset=(-1.1, 0.15))
    _vec(ax, 1 * a1, origin=(0, 0), color=BLUE, lw=3)
    _vec(ax, 1 * a1, origin=1 * a1, color=BLUE, lw=3)
    _vec(ax, a2, origin=2 * a1, color=RED, lw=3)
    _vec(ax, (5, 4), color=GREEN, label="b = (5, 4)", offset=(-0.4, 0.15), lw=1.5)
    ax.text(-0.3, 3.7, "2·a₁ + 1·a₂ = b, so x = (2, 1) solves Ax = b", fontsize=10.5)
    ax.set_title("Column picture: Ax is a recipe mixing the columns")
    save(fig, "column-picture")


@figure
def tangent_slope():
    x = np.linspace(-0.3, 3, 300)
    f = lambda t: 0.5 * t ** 3 - 1.5 * t ** 2 + 2
    df = lambda t: 1.5 * t ** 2 - 3 * t
    fig, ax = plt.subplots(figsize=(7.2, 3.4))
    ax.plot(x, f(x), color=BLUE, lw=2.4)
    x0 = 0.6
    for h, col in ((1.6, ORANGE), (0.8, ORANGE), (0.3, ORANGE)):
        sl = (f(x0 + h) - f(x0)) / h
        xs = np.array([x0 - 0.3, x0 + h + 0.3])
        ax.plot(xs, f(x0) + sl * (xs - x0), color=col, lw=1, alpha=0.4 + 0.2 * (1.6 - h))
        ax.plot(x0 + h, f(x0 + h), "o", color=col, ms=4)
    xs = np.array([x0 - 0.6, x0 + 1.2])
    ax.plot(xs, f(x0) + df(x0) * (xs - x0), color=RED, lw=2.2)
    ax.plot(x0, f(x0), "o", color=RED, ms=6)
    ax.plot(2, f(2), "*", color=GREEN, ms=14)
    ax.text(2.2, f(2) + 0.45, "f′ = 0 at the bottom", color=GREEN)
    ax.text(0.85, 2.05, "tangent: slope f′(x)", color=RED)
    ax.text(1.7, 1.6, "secants (orange) tilt toward\nthe tangent as h shrinks", color=ORANGE, fontsize=10)
    ax.set_xticks([]), ax.set_yticks([])
    ax.set_title("The derivative is the slope you see when you zoom in")
    save(fig, "tangent-slope")


if __name__ == "__main__":
    names = sys.argv[1:] or list(FIGURES)
    for name in names:
        FIGURES[name]()
        print(f"lessons/images/{name}.svg")
