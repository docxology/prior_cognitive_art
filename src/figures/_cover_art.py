from __future__ import annotations

import random
from pathlib import Path

import numpy as np

from ._shared import PALETTE, Circle, FancyArrowPatch, Rectangle, _save_svg, plt


COVER_ART_FILENAME = "prior_cognitive_art_cover_square.png"
COVER_ART_SVG_FILENAME = "prior_cognitive_art_cover_square.svg"
COVER_ART_SIZE_PX = 2048


def _hex_to_rgb(value: str) -> tuple[float, float, float]:
    value = value.lstrip("#")
    return tuple(int(value[i : i + 2], 16) / 255 for i in (0, 2, 4))


def _background_field(size: int = 900) -> np.ndarray:
    axis = np.linspace(-1.0, 1.0, size)
    x, y = np.meshgrid(axis, axis)
    radius = np.sqrt(x**2 + y**2)
    angle = np.arctan2(y, x)
    base = np.array(_hex_to_rgb(PALETTE["paper"]))
    blue = np.array(_hex_to_rgb(PALETTE["blue_fill"]))
    green = np.array(_hex_to_rgb(PALETTE["green_fill"]))
    gold = np.array(_hex_to_rgb(PALETTE["gold_fill"]))
    red = np.array(_hex_to_rgb(PALETTE["red_fill"]))
    purple = np.array(_hex_to_rgb(PALETTE["purple_fill"]))
    braid = np.sin(8 * angle + 10 * radius) * np.exp(-1.25 * radius)
    ripples = 0.035 * np.cos(8 * np.pi * x) * np.sin(5 * np.pi * y)
    field = (
        base
        + blue * (0.20 + 0.10 * np.clip(-x + y, 0, 1))[..., None]
        + green * (0.16 + 0.08 * np.clip(x + y, 0, 1))[..., None]
        + gold * (0.13 + 0.09 * np.clip(-x - y, 0, 1))[..., None]
        + red * (0.11 + 0.07 * np.clip(x - y, 0, 1))[..., None]
        + purple * (0.06 + 0.04 * (1 - np.clip(radius, 0, 1)))[..., None]
    ) / 1.72
    field += (braid * 0.020 + ripples)[..., None] * np.array([0.35, 0.25, 0.48])
    vignette = 1 - 0.16 * np.clip(radius, 0, 1.0)[..., None]
    return np.clip(field * vignette, 0, 1)


def _arrow(
    ax,
    start: tuple[float, float],
    end: tuple[float, float],
    color: str,
    *,
    rad: float = 0.0,
    lw: float = 1.8,
    alpha: float = 0.86,
    scale: float = 18,
) -> None:
    ax.add_patch(
        FancyArrowPatch(
            start,
            end,
            arrowstyle="-|>",
            connectionstyle=f"arc3,rad={rad}",
            mutation_scale=scale,
            lw=lw,
            color=color,
            alpha=alpha,
        )
    )


def _panel(
    ax,
    xy: tuple[float, float],
    wh: tuple[float, float],
    edge: str,
    face: str,
    *,
    alpha: float = 0.86,
    lw: float = 1.35,
) -> None:
    ax.add_patch(Rectangle(xy, wh[0], wh[1], facecolor=face, edgecolor=edge, lw=lw, alpha=alpha))


def _cover_panel(
    ax,
    center: tuple[float, float],
    title: str,
    subtitle: str,
    edge: str,
    face: str,
    *,
    width: float = 0.205,
) -> None:
    """Draw one legible cover concept without paragraph-sized annotation."""
    x, y = center
    _panel(ax, (x - width / 2, y - 0.032), (width, 0.064), edge, face, alpha=0.92, lw=1.7)
    ax.text(x, y + 0.012, title, ha="center", va="center", color=edge, fontsize=10.4, weight="bold")
    ax.text(x, y - 0.014, subtitle, ha="center", va="center", color=PALETTE["muted"], fontsize=7.0)
    return None


def _draw_orbital_field(ax) -> None:
    theta = np.linspace(0, 2 * np.pi, 640)
    orbits = [
        (0.285, 0.020, 3, PALETTE["blue"], 0.20),
        (0.232, 0.024, 4, PALETTE["green"], 0.24),
        (0.178, 0.020, 5, PALETTE["gold"], 0.34),
        (0.118, 0.014, 6, PALETTE["red"], 0.42),
    ]
    for radius, wobble, frequency, color, alpha in orbits:
        r = radius + wobble * np.sin(frequency * theta)
        ax.plot(0.5 + r * np.cos(theta), 0.49 + r * np.sin(theta), color=color, lw=2.1, alpha=alpha)
    for radius, color, alpha in [
        (0.328, PALETTE["blue"], 0.14),
        (0.270, PALETTE["green"], 0.18),
        (0.210, PALETTE["gold"], 0.25),
        (0.145, PALETTE["red"], 0.32),
    ]:
        ax.add_patch(Circle((0.5, 0.49), radius, fill=False, edgecolor=color, lw=1.25, alpha=alpha))


def _draw_center(ax) -> None:
    ax.add_patch(Circle((0.5, 0.49), 0.069, facecolor="#fffaf0", edgecolor=PALETTE["gold"], lw=2.5, alpha=0.98))
    ax.add_patch(Circle((0.5, 0.49), 0.036, facecolor="#ffffff", edgecolor=PALETTE["line"], lw=1.1, alpha=0.95))
    ax.text(0.5, 0.501, "P*", ha="center", va="center", fontsize=25, color=PALETTE["gold"], weight="bold")
    ax.text(0.5, 0.456, "settling prior", ha="center", va="center", fontsize=9.2, color=PALETTE["muted"])
    _arrow(ax, (0.294, 0.500), (0.411, 0.556), PALETTE["blue"], rad=0.28, lw=2.0)
    _arrow(ax, (0.589, 0.556), (0.704, 0.503), PALETTE["green"], rad=0.28, lw=2.0)
    _arrow(ax, (0.704, 0.448), (0.584, 0.395), PALETTE["red"], rad=0.28, lw=2.0)
    _arrow(ax, (0.416, 0.395), (0.294, 0.448), PALETTE["gold"], rad=0.28, lw=2.0)


def draw_square_cover_art(output_dir: Path) -> Path:
    random.seed(0)
    output_dir.mkdir(parents=True, exist_ok=True)
    png_path = output_dir / COVER_ART_FILENAME
    svg_path = output_dir / COVER_ART_SVG_FILENAME

    fig = plt.figure(figsize=(8, 8), dpi=256)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.imshow(_background_field(), extent=(0, 1, 0, 1), origin="lower")
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.set_aspect("equal")
    ax.axis("off")

    for margin, lw, alpha in [(0.032, 2.4, 0.72), (0.052, 1.15, 0.40), (0.073, 0.75, 0.20)]:
        ax.add_patch(
            Rectangle((margin, margin), 1 - 2 * margin, 1 - 2 * margin, fill=False, edgecolor=PALETTE["ink"], lw=lw, alpha=alpha)
        )

    # The cover is a publication mark, not a miniature dashboard. Keep only
    # the argument's four high-level moves so it remains legible as a thumbnail.
    _cover_panel(ax, (0.195, 0.755), "QUESTION GRID", "mechanism / function / history", PALETTE["blue"], PALETTE["blue_fill"], width=0.235)
    _cover_panel(ax, (0.425, 0.755), "REGRESS", "prior → hyperprior → ?", PALETTE["red"], PALETTE["red_fill"], width=0.205)
    _cover_panel(ax, (0.655, 0.755), "STOP RULE", "selection / fixed point", PALETTE["green"], PALETTE["green_fill"], width=0.205)
    _arrow(ax, (0.315, 0.755), (0.320, 0.755), PALETTE["blue"], lw=1.5, scale=12)
    _arrow(ax, (0.530, 0.755), (0.550, 0.755), PALETTE["red"], lw=1.5, scale=12)
    _draw_orbital_field(ax)
    _draw_center(ax)

    _cover_panel(ax, (0.240, 0.245), "MODEL BOUNDARY", "use without ontological shortcut", PALETTE["purple"], PALETTE["purple_fill"], width=0.255)
    _cover_panel(ax, (0.760, 0.245), "NICHE FEEDBACK", "organism ↔ environment", PALETTE["teal"], PALETTE["teal_fill"], width=0.225)
    _cover_panel(ax, (0.500, 0.145), "ART / PRIOR-CRAFT", "staged expectation · material practice · scope ceiling", PALETTE["purple"], PALETTE["purple_fill"], width=0.36)

    ax.text(0.5, 0.912, "PRIOR COGNITIVE ART", ha="center", va="center", fontsize=30, color=PALETTE["ink"], weight="bold")
    ax.text(
        0.5,
        0.870,
        "explanatory kinds / regress / settlement / bounded prior-craft",
        ha="center",
        va="center",
        fontsize=11.8,
        color=PALETTE["muted"],
    )
    ax.text(0.5, 0.087, "Daniel Ari Friedman", ha="center", va="center", fontsize=11.6, color=PALETTE["ink"])

    fig.savefig(png_path, dpi=256, facecolor=fig.get_facecolor(), edgecolor="none")
    _save_svg(fig, svg_path, facecolor=fig.get_facecolor(), edgecolor="none")
    plt.close(fig)
    return png_path
