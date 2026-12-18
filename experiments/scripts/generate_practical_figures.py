"""
Genera las figuras de síntesis práctica del Capítulo 7 (§7.13) en tesis/figuras/:
  1. heatmap_z_by_algo_size.png
  2. gap_distribution_by_algo.png
  3. sensitivity_tornado.png
  4. convergence_comparison.png
  5. hypothesis_verdicts_visual.png

Todas se exportan a 300 DPI en español, paleta Okabe-Ito y sin títulos
superiores redundantes (el título formal lo provee \\caption en LaTeX).
"""

from __future__ import annotations

import json
from pathlib import Path

import matplotlib
import numpy as np
import pandas as pd

matplotlib.use("Agg")
import matplotlib.pyplot as plt

TINTA = "#1a1a1a"
ALGO_COLORS = {
    "ga": "#0072B2",
    "sa": "#E69F00",
    "de": "#009E73",
    "ga_sa": "#CC79A7",
}

plt.rcParams.update(
    {
        "font.family": "sans-serif",
        "font.sans-serif": ["Liberation Sans", "DejaVu Sans", "Arial"],
        "font.size": 11.5,
        "axes.titlesize": 12.5,
        "axes.labelsize": 12,
        "xtick.labelsize": 11,
        "ytick.labelsize": 11,
        "text.color": TINTA,
        "axes.labelcolor": TINTA,
        "axes.edgecolor": TINTA,
        "xtick.color": TINTA,
        "ytick.color": TINTA,
        "figure.facecolor": "white",
        "axes.facecolor": "white",
        "savefig.facecolor": "white",
        "savefig.dpi": 300,
        "savefig.bbox": "tight",
    }
)

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "tesis" / "figuras"
OUT.mkdir(parents=True, exist_ok=True)


def _clean_spines(ax: plt.Axes, grid_axis: str = "y") -> None:
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    if grid_axis:
        ax.grid(axis=grid_axis, alpha=0.25, linewidth=0.8, color="#999999")
        ax.set_axisbelow(True)


def load_comparison() -> pd.DataFrame:
    return pd.read_csv(ROOT / "experiments" / "results" / "comparison.csv")


def load_sensitivity() -> dict:
    with open(ROOT / "experiments" / "results" / "sensitivity.json", encoding="utf-8") as f:
        return json.load(f)


def fig_ranking_heatmap(df: pd.DataFrame) -> None:
    """Heatmap: Z medio por algoritmo × tamaño de instancia."""
    algos = ["ga_sa", "de", "ga", "sa"]
    algo_labels = ["GA-SA", "DE", "GA", "SA"]
    mh = df[df["algorithm"].isin(algos)].copy()
    mh["size"] = mh["instance"].str.extract(r"(small|medium|large)", expand=False)
    pivot = mh.groupby(["algorithm", "size"])["z_value"].mean().unstack()
    pivot = pivot.reindex(algos)[["small", "medium", "large"]]
    pivot.index = algo_labels

    fig, ax = plt.subplots(figsize=(7.8, 3.6))
    im = ax.imshow(pivot.values / 1e6, cmap="YlGnBu", aspect="auto")
    ax.set_xticks(range(3))
    ax.set_xticklabels(
        ["Small\n(n_t=12, n_p=6)", "Medium\n(n_t=12, n_p=6, n_ω=50)", "Large\n(n_t=24, n_p=8)"],
        fontsize=10.5,
    )
    ax.set_yticks(range(4))
    ax.set_yticklabels(algo_labels, fontweight="bold")
    for i in range(4):
        for j in range(3):
            val = pivot.values[i, j]
            ax.text(
                j,
                i,
                f"{val / 1e6:,.0f} M",
                ha="center",
                va="center",
                fontsize=11,
                fontweight="bold",
                color="white" if val > pivot.values.mean() else TINTA,
            )
    cbar = plt.colorbar(im, ax=ax, shrink=0.88, pad=0.03)
    cbar.set_label("Z medio (millones de COP)", fontsize=11)
    fig.tight_layout()
    fig.savefig(OUT / "heatmap_z_by_algo_size.png")
    plt.close(fig)
    print("  ✓ heatmap_z_by_algo_size.png")


def fig_gap_distribution(df: pd.DataFrame) -> None:
    """Histograma de gaps por algoritmo (4 subpaneles legibles)."""
    algos = ["ga_sa", "de", "ga", "sa"]
    labels = ["GA-SA", "DE", "GA", "SA"]
    mh = df[df["algorithm"].isin(algos)].copy()

    fig, axes = plt.subplots(1, 4, figsize=(12.2, 3.4), sharey=True)
    for ax, algo, label in zip(axes, algos, labels):
        color = ALGO_COLORS[algo]
        data = mh[mh["algorithm"] == algo]["gap_percent"].dropna()
        ax.hist(data, bins=18, color=color, alpha=0.80, edgecolor="white", linewidth=0.7)
        med = float(data.median())
        ax.axvline(
            med,
            color="#B22222",
            linestyle="--",
            linewidth=1.6,
            label=f"Mediana: {med:.2f}%",
        )
        ax.set_title(label, fontweight="bold", fontsize=12.5, color=TINTA)
        ax.set_xlabel("Gap (%)", fontsize=11)
        ax.legend(fontsize=9.5, loc="upper right", frameon=True, framealpha=0.92)
        _clean_spines(ax, grid_axis="y")
    axes[0].set_ylabel("Frecuencia (corridas)", fontsize=11.5)
    fig.tight_layout()
    fig.savefig(OUT / "gap_distribution_by_algo.png")
    plt.close(fig)
    print("  ✓ gap_distribution_by_algo.png")


def fig_sensitivity_tornado(sens: dict) -> None:
    """Diagrama tornado de sensibilidad paramétrica."""
    params: dict[str, dict] = {}
    for item in sens["parameter_delta_summary"]:
        p = item["parameter"]
        d = item["delta"]
        g = item["mean_gap_percent"]
        params.setdefault(p, {})[d] = g

    fig, ax = plt.subplots(figsize=(8.2, 3.6))
    labels_map = {
        "demand_variability": "Variabilidad de demanda",
        "costs": "Costos operativos",
        "prices": "Precios de venta",
    }
    bars_left, bars_right, labels = [], [], []
    for p in ["demand_variability", "costs", "prices"]:
        if p not in params:
            continue
        deltas = params[p]
        bars_left.append(min(deltas.values()))
        bars_right.append(max(deltas.values()))
        labels.append(labels_map.get(p, p))

    y_pos = list(range(len(labels)))
    ax.barh(
        y_pos,
        bars_left,
        color="#E69F00",
        alpha=0.88,
        height=0.48,
        label="Perturbación desfavorable (−10%)",
    )
    ax.barh(
        y_pos,
        bars_right,
        color="#0072B2",
        alpha=0.88,
        height=0.48,
        label="Perturbación favorable (+10%)",
    )
    ax.set_yticks(y_pos)
    ax.set_yticklabels(labels, fontsize=11.5)
    ax.set_xlabel("Variación en el beneficio esperado Z (%)", fontsize=12)
    ax.axvline(0, color=TINTA, linewidth=1.0)
    ax.legend(loc="lower right", fontsize=10.5, frameon=True, framealpha=0.95)
    _clean_spines(ax, grid_axis="x")
    fig.tight_layout()
    fig.savefig(OUT / "sensitivity_tornado.png")
    plt.close(fig)
    print("  ✓ sensitivity_tornado.png")


def fig_convergence_comparison() -> None:
    """Curvas de convergencia promedio normalizadas desde comparison_traces.csv."""
    traces_path = ROOT / "experiments" / "results" / "comparison_traces.csv"
    if not traces_path.exists():
        print("  ⚠ comparison_traces.csv no encontrado — omitiendo convergence_comparison")
        return

    traces = pd.read_csv(traces_path)
    algos = ["ga_sa", "de", "ga", "sa"]
    labels = {"ga_sa": "GA-SA", "de": "DE", "ga": "GA", "sa": "SA"}

    # Normalizamos cada corrida respecto al rango observado [Z_min_inst, Z_max_inst]
    # para agregar de forma comparable Small, Medium y Large sobre una malla común.
    inst_min = traces.groupby("instance")["current_fitness"].min()
    inst_max = traces.groupby("instance")["best_fitness"].max()

    grid_zoom = np.linspace(0.0, 2500.0, 250)
    grid_full = np.linspace(0.0, 15000.0, 300)

    curves_zoom: dict[str, np.ndarray] = {}
    curves_full: dict[str, np.ndarray] = {}

    for algo in algos:
        sub = traces[traces["algorithm"] == algo]
        if sub.empty:
            continue
        runs_z, runs_f = [], []
        for (inst, _seed), g in sub.groupby(["instance", "seed"], sort=False):
            g = g.sort_values(["n_evaluations", "iteration"])
            x = g["n_evaluations"].to_numpy(dtype=float)
            z = g["best_fitness"].to_numpy(dtype=float)
            z0 = float(inst_min.loc[inst])
            z1 = float(inst_max.loc[inst])
            denom = max(z1 - z0, 1e-9)
            y = np.clip((z - z0) / denom, 0.0, 1.0)
            x_u, idx = np.unique(x, return_index=True)
            y_u = y[idx]
            # Tras terminar su presupuesto (p. ej. SA en ~885 evals), mantiene best-so-far.
            runs_z.append(np.interp(grid_zoom, x_u, y_u, left=y_u[0], right=y_u[-1]))
            runs_f.append(np.interp(grid_full, x_u, y_u, left=y_u[0], right=y_u[-1]))
        curves_zoom[algo] = np.mean(runs_z, axis=0)
        curves_full[algo] = np.mean(runs_f, axis=0)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.3), sharey=True)

    for algo in algos:
        if algo not in curves_zoom:
            continue
        c = ALGO_COLORS[algo]
        lbl = labels[algo]
        ax1.plot(grid_zoom, curves_zoom[algo], color=c, linewidth=2.3, label=lbl)
        ax2.plot(grid_full, curves_full[algo], color=c, linewidth=2.3, label=lbl)

    ax1.set_title("Fase inicial (0–2,500 evaluaciones)", fontsize=12, fontweight="bold")
    ax2.set_title("Horizonte completo (0–15,000 evaluaciones)", fontsize=12, fontweight="bold")
    ax1.set_xlabel("Evaluaciones de fitness", fontsize=11.5)
    ax2.set_xlabel("Evaluaciones de fitness", fontsize=11.5)
    ax1.set_ylabel("Calidad normalizada best-so-far", fontsize=11.5)
    ax1.set_ylim(0.25, 1.03)
    ax1.axvline(1000, color="#777777", linestyle=":", linewidth=1.2)
    ax1.text(1040, 0.30, "1,000 evals", fontsize=9.5, color="#555555")

    _clean_spines(ax1, grid_axis="both")
    _clean_spines(ax2, grid_axis="both")
    ax2.legend(
        loc="lower right",
        fontsize=10.5,
        frameon=True,
        framealpha=0.95,
        edgecolor="#CCCCCC",
        title="Algoritmo",
        title_fontsize=10.5,
    )
    fig.tight_layout()
    fig.savefig(OUT / "convergence_comparison.png")
    plt.close(fig)
    print("  ✓ convergence_comparison.png")


def fig_hypothesis_verdict() -> None:
    """Comparación visual entre umbrales a priori y resultados en campaña v1."""
    fig, ax = plt.subplots(figsize=(8.6, 3.8))
    hypotheses = [
        "H1: Mejora vs. baseline\n(umbral ≥ 5%)",
        "H2: Gap GA-SA vs. mejor MH\n(umbral ≤ 2%, calidad)",
        "H3: Reducción inventario total\n(umbral ≥ 15%)",
    ]
    thresholds = [5.0, 2.0, 15.0]
    # Valores reportados en Tabla 12 / §7.4 para campaña v1:
    # H1: 1.10% (mejor MH sobre baseline), H2: |gap| = 0.02% <= 2%, H3: 17.5% media pero mediana/Wilcoxon p=0.455 (~12.2% GA-SA)
    actuals = [1.10, 0.02, 12.20]
    verdicts = ["No soportada", "Soportada (calidad)", "No soportada"]
    colors_v = ["#E69F00", "#009E73", "#E69F00"]

    x = np.arange(len(hypotheses))
    ax.bar(
        x - 0.19,
        thresholds,
        0.34,
        label="Umbral definido a priori",
        color="#E2E5E9",
        edgecolor="#7F8C8D",
        linewidth=1.2,
    )
    bars_actual = ax.bar(
        x + 0.19,
        actuals,
        0.34,
        label="Resultado observado (campaña v1)",
        color=colors_v,
        edgecolor="white",
        linewidth=1.0,
    )

    for i, (bar, v) in enumerate(zip(bars_actual, verdicts)):
        ax.text(
            bar.get_x() + bar.get_width() / 2 + 0.03,
            bar.get_height() + 0.45,
            f"{actuals[i]:.2f}%\n{v}",
            ha="center",
            va="bottom",
            fontsize=9.2,
            fontweight="bold",
            color=TINTA,
        )

    ax.set_xticks(x)
    ax.set_xticklabels(hypotheses, fontsize=10.5)
    ax.set_ylabel("Magnitud (%)", fontsize=11.5)
    ax.legend(loc="upper left", fontsize=10.5, frameon=True, framealpha=0.95)
    ax.set_ylim(0, 19.5)
    _clean_spines(ax, grid_axis="y")
    fig.tight_layout()
    fig.savefig(OUT / "hypothesis_verdicts_visual.png")
    plt.close(fig)
    print("  ✓ hypothesis_verdicts_visual.png")


if __name__ == "__main__":
    print("\n  Generando figuras de síntesis de resultados (Capítulo 7)...")
    df_comp = load_comparison()
    sens_data = load_sensitivity()

    fig_ranking_heatmap(df_comp)
    fig_gap_distribution(df_comp)
    fig_sensitivity_tornado(sens_data)
    fig_convergence_comparison()
    fig_hypothesis_verdict()

    print(f"\n  ✓ Figuras guardadas en {OUT}/")
