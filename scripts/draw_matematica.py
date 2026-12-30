"""Draw the Matemática cards' formulas and figures into static/img/matematica/.

Run from the repo root, after changing memi_school/categories/matematica*.py:

    uv run --with matplotlib python scripts/draw_matematica.py

Formulas are matplotlib mathtext, as memi world draws its own. Figures carry
no labels: the card's answer is the figure's name.
"""

import math
import pathlib

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Wedge

from memi_school.categories import matematica7

OUT = pathlib.Path(__file__).resolve().parent.parent / "static" / "img" / "matematica"
INK = "#1a2233"
FILL = "#cfe3d6"  # pale chalkboard green
ACCENT = "#2E7D4F"


def save(fig, name):
    fig.savefig(OUT / f"{matematica7.slug(name)}.svg", format="svg",
                bbox_inches="tight", pad_inches=0.25, transparent=True)
    plt.close(fig)


def formula(name, latex):
    fig = plt.figure(figsize=(6, 2))
    fig.text(0.5, 0.5, f"${latex}$", fontsize=36, ha="center", va="center", color=INK)
    save(fig, name)


def canvas(w=5, h=4):
    fig, ax = plt.subplots(figsize=(w, h))
    ax.set_aspect("equal")
    ax.axis("off")
    return fig, ax


def shape(name, points):
    fig, ax = canvas()
    ax.add_patch(Polygon(points, closed=True, facecolor=FILL, edgecolor=INK, lw=3))
    xs, ys = zip(*points)
    ax.set_xlim(min(xs) - 0.3, max(xs) + 0.3)
    ax.set_ylim(min(ys) - 0.3, max(ys) + 0.3)
    save(fig, name)


def regular(n, r=1.0):
    start = math.pi / 2
    return [(r * math.cos(start + 2 * math.pi * k / n),
             r * math.sin(start + 2 * math.pi * k / n)) for k in range(n)]


def number_line():
    # Few numbers, large: on a card it is drawn about 400px wide.
    fig, ax = plt.subplots(figsize=(8, 2))
    ax.axis("off")
    ax.annotate("", xy=(3.7, 0), xytext=(-3.7, 0),
                arrowprops={"arrowstyle": "<|-|>", "color": INK, "lw": 3, "mutation_scale": 25})
    for k in range(-3, 4):
        ax.plot([k, k], [-0.18, 0.18], color=INK, lw=3)
        ax.text(k, -0.4, str(k).replace("-", "−"), ha="center", va="top",
                fontsize=22, color=INK)
    ax.plot([-2, 1], [0, 0], "o", color=ACCENT, ms=16)
    ax.set_xlim(-4, 4)
    ax.set_ylim(-1.2, 0.5)
    save(fig, "Reta numérica")


def similar_triangles():
    fig, ax = canvas(6, 3.5)
    small = [(0, 0), (2, 0), (0.6, 1.4)]
    big = [(3, 0), (6.6, 0), (4.08, 2.52)]
    for pts in (small, big):
        ax.add_patch(Polygon(pts, closed=True, facecolor=FILL, edgecolor=INK, lw=3))
    ax.set_xlim(-0.3, 6.9)
    ax.set_ylim(-0.3, 2.8)
    save(fig, "Triângulos semelhantes")


def chart(name, draw):
    fig, ax = plt.subplots(figsize=(5.5, 4))
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    ax.tick_params(colors=INK, labelsize=12)
    draw(ax)
    save(fig, name)


def bars(ax):
    ax.bar(["A", "B", "C", "D", "E"], [5, 8, 3, 6, 4], color=ACCENT, width=0.6)


def histogram(ax):
    ax.bar([140, 150, 160, 170, 180], [3, 7, 10, 6, 2], width=10, align="edge",
           color=ACCENT, edgecolor="white", lw=2)
    ax.set_xticks([140, 150, 160, 170, 180, 190])


def lines(ax):
    ax.plot(range(1, 13), [8, 9, 12, 15, 19, 24, 27, 27, 23, 18, 12, 9],
            color=ACCENT, lw=3, marker="o")
    ax.set_xticks(range(1, 13))


def pie():
    fig, ax = canvas(4.5, 4.5)
    start = 90
    for share, color in zip([0.4, 0.25, 0.2, 0.15],
                            [ACCENT, "#7fb894", FILL, "#e9c46a"]):
        ax.add_patch(Wedge((0, 0), 1, start, start + 360 * share,
                           facecolor=color, edgecolor="white", lw=3))
        start += 360 * share
    ax.set_xlim(-1.1, 1.1)
    ax.set_ylim(-1.1, 1.1)
    save(fig, "Gráfico circular")


def stem_and_leaf():
    rows = [("1", "2 5 7"), ("2", "0 3 3 8 9"), ("3", "1 4 6"), ("4", "0 2")]
    fig = plt.figure(figsize=(4, 3))
    for i, (stem, leaves) in enumerate(rows):
        y = 0.82 - i * 0.2
        fig.text(0.3, y, stem, fontsize=24, ha="right", va="center", color=INK,
                 family="monospace")
        fig.text(0.4, y, leaves, fontsize=24, ha="left", va="center", color=INK,
                 family="monospace")
    fig.add_artist(plt.Line2D([0.35, 0.35], [0.05, 0.95], color=INK, lw=2.5))
    save(fig, "Diagrama de caule-e-folhas")


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for name, latex in matematica7.FORMULAS.items():
        formula(name, latex)
    number_line()
    shape("Quadrado", [(0, 0), (2, 0), (2, 2), (0, 2)])
    shape("Retângulo", [(0, 0), (3.2, 0), (3.2, 1.8), (0, 1.8)])
    shape("Losango", [(0, 1.2), (1.6, 0), (3.2, 1.2), (1.6, 2.4)])
    shape("Paralelogramo", [(0, 0), (3, 0), (3.9, 1.8), (0.9, 1.8)])
    shape("Trapézio isósceles", [(0, 0), (3.4, 0), (2.5, 1.8), (0.9, 1.8)])
    shape("Trapézio retângulo", [(0, 0), (3.4, 0), (2.2, 1.8), (0, 1.8)])
    shape("Papagaio", [(1.2, 3), (2.2, 2.1), (1.2, 0), (0.2, 2.1)])
    shape("Pentágono regular", regular(5))
    shape("Hexágono regular", regular(6))
    shape("Octógono regular", regular(8))
    similar_triangles()
    chart("Gráfico de barras", bars)
    chart("Histograma", histogram)
    chart("Gráfico de linhas", lines)
    pie()
    stem_and_leaf()
    drawn = {matematica7.slug(n) for n in [*matematica7.FORMULAS, *matematica7.DRAWN]}
    made = {p.stem for p in OUT.glob("*.svg")}
    missing = drawn - made
    print(f"{len(made)} drawn in {OUT}" + (f"; MISSING {sorted(missing)}" if missing else ""))


if __name__ == "__main__":
    main()
