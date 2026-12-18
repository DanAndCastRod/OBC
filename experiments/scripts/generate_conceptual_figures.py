"""
Genera los diagramas conceptuales del Capítulo 6 en alta resolución (300 DPI),
sin superposiciones de texto ni márgenes muertos:
  1. tesis/figuras/fig_neighborhood_operators.png      (Figura 7)
  2. tesis/figuras/fig_exploration_exploitation.png    (Figura 8)

Uso:
    python experiments/scripts/generate_conceptual_figures.py
"""

from __future__ import annotations

from pathlib import Path

import matplotlib
import numpy as np

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Wedge

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "tesis" / "figuras"
OUT.mkdir(parents=True, exist_ok=True)

INK = "#17202A"
MUTED = "#52606D"
BORDER = "#CBD2D9"
BG_CARD = "#F8FAFC"
CYAN_LINE = "#0097B2"
CYAN_FILL = "#E0F7FA"
TEAL_LINE = "#00796B"
TEAL_FILL = "#E0F2F1"
INACTIVE_LINE = "#9AA5B1"
INACTIVE_FILL = "#F1F5F9"

C_GA = "#0072B2"
C_SA = "#E69F00"
C_DE = "#009E73"
C_GASA = "#CC79A7"

plt.rcParams.update(
    {
        "font.family": "sans-serif",
        "font.sans-serif": ["Liberation Sans", "DejaVu Sans", "Arial"],
        "mathtext.fontset": "dejavusans",
    }
)


def _rbox(
    ax: plt.Axes,
    x: float,
    y: float,
    w: float,
    h: float,
    fc: str = "white",
    ec: str = BORDER,
    lw: float = 1.4,
    r: float = 0.12,
    zorder: int = 2,
) -> FancyBboxPatch:
    patch = FancyBboxPatch(
        (x, y),
        w,
        h,
        boxstyle=f"round,pad=0,rounding_size={r}",
        facecolor=fc,
        edgecolor=ec,
        linewidth=lw,
        zorder=zorder,
    )
    ax.add_patch(patch)
    return patch


def _draw_chromosome(
    ax: plt.Axes,
    x0: float,
    y0: float,
    y_vals: list[int],
    q_vals: list[int],
    hi_cols: set[int] | None = None,
    hi_only_q: bool = False,
    label_prefix: str = "",
) -> None:
    hi_cols = hi_cols or set()
    cw, ch, gap = 0.72, 0.45, 0.07
    if label_prefix:
        ax.text(
            x0 - 0.14,
            y0 + ch + 0.08 + ch / 2,
            f"y ({label_prefix})",
            ha="right",
            va="center",
            fontsize=9.2,
            fontweight="bold",
            color=CYAN_LINE,
        )
        ax.text(
            x0 - 0.14,
            y0 + ch / 2,
            f"q ({label_prefix})",
            ha="right",
            va="center",
            fontsize=9.2,
            fontweight="bold",
            color=TEAL_LINE,
        )

    for idx, (yv, qv) in enumerate(zip(y_vals, q_vals)):
        cx = x0 + idx * (cw + gap)
        active = yv == 1
        is_hi = idx in hi_cols

        fc_y = CYAN_FILL if active else INACTIVE_FILL
        ec_y = CYAN_LINE if active else INACTIVE_LINE
        lw_y = 2.4 if (is_hi and not hi_only_q) else 1.3
        if is_hi and not hi_only_q:
            fc_y = "#B2EBF2"
        _rbox(ax, cx, y0 + ch + 0.08, cw, ch, fc=fc_y, ec=ec_y, lw=lw_y, r=0.08)
        ax.text(
            cx + cw / 2,
            y0 + ch + 0.08 + ch / 2,
            str(yv),
            ha="center",
            va="center",
            fontsize=10,
            fontweight="bold" if (is_hi and not hi_only_q) else "normal",
            color=INK if active else MUTED,
        )

        fc_q = TEAL_FILL if active else INACTIVE_FILL
        ec_q = TEAL_LINE if active else INACTIVE_LINE
        lw_q = 2.4 if is_hi else 1.3
        if is_hi:
            fc_q = "#B2DFDB"
        _rbox(ax, cx, y0, cw, ch, fc=fc_q, ec=ec_q, lw=lw_q, r=0.08)
        ax.text(
            cx + cw / 2,
            y0 + ch / 2,
            str(qv),
            ha="center",
            va="center",
            fontsize=9.5,
            fontweight="bold" if is_hi else "normal",
            color=INK if active else MUTED,
        )


def build_neighborhood_operators() -> None:
    """Figura 7: Representación visual de los tres operadores de vecindad."""
    fig, ax = plt.subplots(figsize=(12.2, 7.2), dpi=300)
    ax.set_xlim(0, 14.2)
    ax.set_ylim(0, 8.4)
    ax.axis("off")

    base_y = [1, 1, 0, 1, 0, 1]
    base_q = [750, 420, 0, 1000, 0, 300]

    # --- Panel 1: N_toggle ---
    _rbox(ax, 0.2, 5.7, 13.8, 2.45, fc=BG_CARD, ec=BORDER, lw=1.2, r=0.18, zorder=1)
    ax.text(
        0.55,
        7.82,
        r"$N_{\mathrm{toggle}}$ — Exploración estructural (activación / desactivación de periodos)",
        fontsize=11.5,
        fontweight="bold",
        color=INK,
        va="center",
    )
    ax.text(
        13.65,
        7.82,
        r"Invierte $k$ bits de $y_t$ y repara $q_t$",
        fontsize=9.5,
        color=MUTED,
        ha="right",
        va="center",
    )
    _draw_chromosome(ax, 1.32, 6.14, base_y, base_q, label_prefix="antes")
    arr1 = FancyArrowPatch(
        (6.28, 6.62),
        (7.42, 6.62),
        arrowstyle="-|>",
        mutation_scale=16,
        linewidth=2.2,
        color=CYAN_LINE,
    )
    ax.add_patch(arr1)
    ax.text(
        6.85,
        6.88,
        "toggle\n(t = 3)",
        ha="center",
        va="bottom",
        fontsize=9.3,
        fontweight="bold",
        color=CYAN_LINE,
    )
    _draw_chromosome(
        ax,
        8.92,
        6.14,
        [1, 1, 1, 1, 0, 1],
        [750, 420, 537, 1000, 0, 300],
        hi_cols={2},
        label_prefix="nuevo",
    )
    ax.text(
        0.55,
        5.88,
        r"Efecto: salta entre subespacios de periodos activos; al activar $t=3$ muestrea $q_3 \sim U[Q^{\min}, Q^{\max}]$.",
        fontsize=9.2,
        color=MUTED,
        style="italic",
    )

    # --- Panel 2: N_quantity ---
    _rbox(ax, 0.2, 2.95, 13.8, 2.45, fc=BG_CARD, ec=BORDER, lw=1.2, r=0.18, zorder=1)
    ax.text(
        0.55,
        5.07,
        r"$N_{\mathrm{quantity}}$ — Explotación local (ajuste continuo de lotes activos)",
        fontsize=11.5,
        fontweight="bold",
        color=INK,
        va="center",
    )
    ax.text(
        13.65,
        5.07,
        r"Ruido gaussiano en periodos con $y_t = 1$",
        fontsize=9.5,
        color=MUTED,
        ha="right",
        va="center",
    )
    _draw_chromosome(ax, 1.32, 3.39, base_y, base_q, label_prefix="antes")
    arr2 = FancyArrowPatch(
        (6.28, 3.87),
        (7.42, 3.87),
        arrowstyle="-|>",
        mutation_scale=16,
        linewidth=2.2,
        color=TEAL_LINE,
    )
    ax.add_patch(arr2)
    ax.text(
        6.85,
        4.12,
        r"$\mathcal{N}(0, \delta Q^{\max})$" + "\n" + r"($\delta = 0.15$)",
        ha="center",
        va="bottom",
        fontsize=9.0,
        fontweight="bold",
        color=TEAL_LINE,
    )
    _draw_chromosome(
        ax,
        8.92,
        3.39,
        [1, 1, 0, 1, 0, 1],
        [712, 480, 0, 955, 0, 328],
        hi_cols={0, 1, 3, 5},
        hi_only_q=True,
        label_prefix="nuevo",
    )
    ax.text(
        0.55,
        3.13,
        "Efecto: refina las cantidades de producción manteniendo intacta la estructura binaria de setup.",
        fontsize=9.2,
        color=MUTED,
        style="italic",
    )

    # --- Panel 3: N_mixta ---
    _rbox(ax, 0.2, 0.2, 13.8, 2.45, fc=BG_CARD, ec=BORDER, lw=1.2, r=0.18, zorder=1)
    ax.text(
        0.55,
        2.32,
        r"$N_{\mathrm{mixta}}$ — Vecindario compuesto para SA y búsqueda local de GA-SA",
        fontsize=11.5,
        fontweight="bold",
        color=INK,
        va="center",
    )

    # Gráfico circular contenido dentro del tercer panel
    ax_pie = fig.add_axes([0.14, 0.145, 0.155, 0.155])
    ax_pie.set_aspect("equal")
    ax_pie.axis("off")
    for th1, th2, col in [
        (90, 225, CYAN_LINE),
        (225, 340, TEAL_LINE),
        (340, 450, "#475569"),
    ]:
        ax_pie.add_patch(
            Wedge((0, 0), 0.92, th1, th2, facecolor=col, edgecolor="white", linewidth=2.0)
        )
    ax_pie.set_xlim(-1.05, 1.05)
    ax_pie.set_ylim(-1.05, 1.05)

    items = [
        (
            CYAN_LINE,
            r"Probabilidad $p_{\mathrm{toggle}}$:",
            r"aplica $N_{\mathrm{toggle}}$ (diversificación estructural)",
        ),
        (
            TEAL_LINE,
            r"Probabilidad $p_{\mathrm{quantity}}$:",
            r"aplica $N_{\mathrm{quantity}}$ (intensificación de lotes)",
        ),
        (
            "#475569",
            r"Probabilidad $1 - p_{\mathrm{toggle}} - p_{\mathrm{quantity}}$:",
            "aplica ambos operadores en secuencia + reparación",
        ),
    ]
    for idx, (col, title_txt, desc_txt) in enumerate(items):
        yy = 1.68 - idx * 0.48
        _rbox(ax, 3.65, yy - 0.12, 0.26, 0.24, fc=col, ec="white", lw=1.0, r=0.05)
        ax.text(4.05, yy, title_txt, fontsize=9.8, fontweight="bold", color=INK, va="center")
        ax.text(7.90, yy, desc_txt, fontsize=9.6, color=MUTED, va="center")

    _rbox(ax, 11.35, 2.02, 2.30, 0.42, fc="#E0F7FA", ec=CYAN_LINE, lw=1.3, r=0.10)
    ax.text(
        12.50,
        2.23,
        "Usado en SA y GA-SA",
        ha="center",
        va="center",
        fontsize=9.2,
        fontweight="bold",
        color=INK,
    )

    fig.savefig(OUT / "fig_neighborhood_operators.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print("  ✓ fig_neighborhood_operators.png")


def build_exploration_exploitation() -> None:
    """Figura 8: Posicionamiento de los 4 algoritmos en el espectro exploración–explotación."""
    fig, ax = plt.subplots(figsize=(11.8, 5.8), dpi=300)
    ax.set_xlim(0, 12.4)
    ax.set_ylim(0, 6.4)
    ax.axis("off")

    bx0, bx1, by0, by1 = 0.8, 11.6, 3.35, 3.95
    cmap = LinearSegmentedColormap.from_list("exp_spec", ["#22B8CF", "#0B7285", "#1E3A5F"])
    grad = np.linspace(0, 1, 400).reshape(1, -1)
    ax.imshow(
        grad,
        extent=(bx0, bx1, by0, by1),
        origin="lower",
        aspect="auto",
        cmap=cmap,
        zorder=2,
    )
    _rbox(
        ax,
        bx0 - 0.04,
        by0 - 0.04,
        (bx1 - bx0) + 0.08,
        (by1 - by0) + 0.08,
        fc="none",
        ec="#64748B",
        lw=1.6,
        r=0.10,
        zorder=3,
    )

    ax.text(bx0, by1 + 0.46, "(Diversificación)", fontsize=10, color=MUTED, ha="left", va="center")
    ax.text(bx0, by1 + 0.18, "EXPLORACIÓN", fontsize=12, fontweight="bold", color="#0B7285", ha="left", va="center")
    ax.text(bx1, by1 + 0.46, "(Intensificación)", fontsize=10, color=MUTED, ha="right", va="center")
    ax.text(bx1, by1 + 0.18, "EXPLOTACIÓN", fontsize=12, fontweight="bold", color="#1E3A5F", ha="right", va="center")

    def _badge(
        x: float,
        above: bool,
        name: str,
        color: str,
        line1: str,
        line2: str,
        is_star: bool = False,
    ) -> None:
        cy = (by0 + by1) / 2
        if is_star:
            ax.scatter([x], [cy], marker="*", s=260, color="white", edgecolors=INK, linewidths=1.4, zorder=6)
        else:
            ax.scatter([x], [cy], s=140, facecolors="none", edgecolors="white", linewidths=2.4, zorder=6)

        if above:
            by_chip = 4.78
            ax.plot([x, x], [by1 + 0.04, by_chip], color=color, linestyle="--", linewidth=1.6, zorder=4)
            w = 1.05 if len(name) <= 3 else 1.40
            _rbox(ax, x - w / 2, by_chip, w, 0.48, fc="white", ec=color, lw=2.2, r=0.12, zorder=5)
            ax.text(x, by_chip + 0.24, name, ha="center", va="center", fontsize=11.5, fontweight="bold", color=INK, zorder=6)
            ax.text(x, by_chip + 0.80, f"{line1}\n{line2}", ha="center", va="center", fontsize=9.6, color=MUTED)
        else:
            by_chip = 2.15
            ax.plot([x, x], [by_chip + 0.48, by0 - 0.04], color=color, linestyle="--", linewidth=1.6, zorder=4)
            w = 1.05 if len(name) <= 3 else 1.45
            _rbox(ax, x - w / 2, by_chip, w, 0.48, fc="white", ec=color, lw=2.2, r=0.12, zorder=5)
            ax.text(x, by_chip + 0.24, name, ha="center", va="center", fontsize=11.5, fontweight="bold", color=INK, zorder=6)
            ax.text(x, by_chip - 0.36, f"{line1}\n{line2}", ha="center", va="center", fontsize=9.6, color=MUTED)

    # Separación amplia (>3.4 unidades entre badges del mismo nivel)
    _badge(3.2, True, "SA", C_SA, "Trayectoria: T alta → T baja", "Enfriamiento geométrico + reheating")
    _badge(3.9, False, "GA", C_GA, "Población diversa", "Cruce de 2 puntos + mutación mixta")
    _badge(7.6, False, "GA-SA", C_GASA, "Balance global–local", "GA poblacional + SA periódico (top-k)", is_star=True)
    _badge(8.8, True, "DE", C_DE, "Exploración dirigida", "Mutación DE/best/1/bin + selección greedy")

    # Cajas inferiores con texto alineado a la izquierda en 2 columnas internas limpias
    _rbox(ax, 0.8, 0.16, 4.55, 1.15, fc=BG_CARD, ec="#BAE6FD", lw=1.3, r=0.14)
    ax.text(3.075, 1.07, "Mecanismos de exploración", ha="center", va="center", fontsize=10.3, fontweight="bold", color="#0B7285")
    ax.text(1.02, 0.72, r"• Toggle de setup ($N_{\mathrm{toggle}}$)", ha="left", va="center", fontsize=9.0, color=INK)
    ax.text(1.02, 0.40, "• Mutación mixta", ha="left", va="center", fontsize=9.0, color=INK)
    ax.text(3.38, 0.72, "• Cruce de 2 puntos", ha="left", va="center", fontsize=9.0, color=INK)
    ax.text(3.38, 0.40, "• Reheating adaptativo", ha="left", va="center", fontsize=9.0, color=INK)

    _rbox(ax, 7.05, 0.16, 4.55, 1.15, fc=BG_CARD, ec="#CBD5E1", lw=1.3, r=0.14)
    ax.text(9.325, 1.07, "Mecanismos de explotación", ha="center", va="center", fontsize=10.3, fontweight="bold", color="#1E3A5F")
    ax.text(7.27, 0.72, r"• Perturbación ($N_{\mathrm{quantity}}$)", ha="left", va="center", fontsize=9.0, color=INK)
    ax.text(7.27, 0.40, "• Selección greedy (DE)", ha="left", va="center", fontsize=9.0, color=INK)
    ax.text(9.45, 0.72, "• Torneo y elitismo", ha="left", va="center", fontsize=9.0, color=INK)
    ax.text(9.45, 0.40, "• Enfriamiento SA", ha="left", va="center", fontsize=9.0, color=INK)

    _rbox(ax, 5.55, 0.38, 1.30, 0.72, fc="white", ec=C_SA, lw=1.5, r=0.12)
    ax.text(
        6.20,
        0.74,
        "Metropolis\n" + r"$P = e^{\Delta / T}$",
        ha="center",
        va="center",
        fontsize=9.2,
        fontweight="bold",
        color=INK,
    )

    fig.savefig(OUT / "fig_exploration_exploitation.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print("  ✓ fig_exploration_exploitation.png")


if __name__ == "__main__":
    print("Generando diagramas conceptuales del Capítulo 6...")
    build_neighborhood_operators()
    build_exploration_exploitation()
    print("Listo.")
