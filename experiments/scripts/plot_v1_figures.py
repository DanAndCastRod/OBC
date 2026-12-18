"""
Regenerador unificado de figuras de la campaña diagnóstica (v1) y complejidad
computacional con el tema visual Okabe-Ito (300 DPI, tipografía legible y 100%
en español):

  1. boxplot_fitness.png             -> Distribución de Z por algoritmo
  2. pareto_quality_time.png         -> Frente calidad vs. tiempo computacional
  3. service_level_comparison.png    -> Nivel de servicio por algoritmo
  4. performance_profile.png         -> Perfil de desempeño de Dolan-Moré
  5. convergence_profiles.png        -> Perfiles de convergencia normalizados
  6. complexity_loglog_scaling.png   -> Escalabilidad empírica O(N) (log-log)
  7. diversity_profiles.png          -> Perfiles de diversidad poblacional
  8. cprofile_component_breakdown.png-> Desglose de tiempo por componente

En tesis/figuras/ las figuras se exportan SIN título superior incrustado para
evitar duplicar el pie formal \\caption{Figura N. ...} de LaTeX. En
docs/presentacion/figuras/ se conserva el título en boxplot_fitness.png (la
diapositiva S9 no tiene encabezado <h3> encima de la imagen).
"""

from __future__ import annotations

import shutil
import sys
from pathlib import Path

sys.path.insert(0, ".")

import matplotlib
import numpy as np
import pandas as pd

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

ALGO_ORDER = ["baseline", "ga", "sa", "de", "ga_sa", "cbc_exact"]
MH_ORDER = ["ga", "sa", "de", "ga_sa"]

ALGO_LABELS_PLOT = {
    "baseline": "Baseline",
    "ga": "GA",
    "sa": "SA",
    "de": "DE",
    "ga_sa": "GA-SA",
    "cbc_exact": "CBC (exacto)",
}

TINTA = "#1a1a1a"
ALGO_COLORS = {
    "baseline": "#666666",
    "ga": "#0072B2",
    "sa": "#E69F00",
    "de": "#009E73",
    "ga_sa": "#CC79A7",
    "cbc_exact": "#1a1a1a",
}

FS_TITULO = 15
FS_EJE = 13.5
FS_TICK = 12.5
FS_LEYENDA = 12

plt.rcParams.update(
    {
        "figure.facecolor": "white",
        "axes.facecolor": "white",
        "savefig.facecolor": "white",
        "savefig.dpi": 300,
        "text.color": TINTA,
        "axes.labelcolor": TINTA,
        "axes.edgecolor": TINTA,
        "xtick.color": TINTA,
        "ytick.color": TINTA,
        "font.family": "sans-serif",
        "font.sans-serif": ["Liberation Sans", "DejaVu Sans", "Arial"],
        "font.size": FS_TICK,
    }
)

_FMT_MILLONES = FuncFormatter(lambda v, _pos: f"{v:,.0f}")

DEST_TESIS = Path("tesis/figuras")
DEST_PRESENTACION = Path("docs/presentacion/figuras")


def _estilizar_ejes(ax: plt.Axes, grid_axis: str = "y") -> None:
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_linewidth(0.8)
    ax.spines["bottom"].set_linewidth(0.8)
    ax.grid(axis=grid_axis, alpha=0.25, linewidth=0.8, color="#999999")
    ax.set_axisbelow(True)
    ax.tick_params(labelsize=FS_TICK, color="#999999")


def _guardar_tesis(fig: plt.Figure, nombre: str, copy_to_pres: bool = False) -> Path:
    DEST_TESIS.mkdir(parents=True, exist_ok=True)
    ruta_tesis = DEST_TESIS / nombre
    fig.savefig(ruta_tesis, dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    if copy_to_pres:
        DEST_PRESENTACION.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ruta_tesis, DEST_PRESENTACION / nombre)
        print(f"  ✓ {nombre}: {ruta_tesis} -> {DEST_PRESENTACION / nombre}")
    else:
        print(f"  ✓ {nombre}: {ruta_tesis}")
    return ruta_tesis


def plot_boxplot_fitness(comparison_csv: Path) -> None:
    df = pd.read_csv(comparison_csv)
    algos = [a for a in ALGO_ORDER if a in df["algorithm"].unique()]
    data = [df[df["algorithm"] == a]["z_value"].to_numpy() / 1e6 for a in algos]
    labels = [ALGO_LABELS_PLOT.get(a, a) for a in algos]

    for destino, con_titulo in [
        (DEST_TESIS / "boxplot_fitness.png", False),
        (DEST_PRESENTACION / "boxplot_fitness.png", True),
    ]:
        fig, ax = plt.subplots(figsize=(10.5, 5.8))
        bp = ax.boxplot(data, patch_artist=True, widths=0.55)
        for i, algo in enumerate(algos):
            color = ALGO_COLORS.get(algo, "#666666")
            bp["boxes"][i].set(
                facecolor=color, alpha=0.35, edgecolor=color, linewidth=1.8
            )
            for whisker in bp["whiskers"][2 * i : 2 * i + 2]:
                whisker.set(color=color, linewidth=1.6)
            for cap in bp["caps"][2 * i : 2 * i + 2]:
                cap.set(color=color, linewidth=1.6)
            bp["medians"][i].set(color=TINTA, linewidth=2.2)
            for flier in bp["fliers"][i : i + 1]:
                flier.set(
                    marker="o",
                    markersize=5.5,
                    markerfacecolor=color,
                    markeredgecolor="white",
                    markeredgewidth=1.0,
                    alpha=0.9,
                )
        ax.set_xticks(range(1, len(labels) + 1))
        ax.set_xticklabels(labels, fontsize=FS_TICK)
        if con_titulo:
            ax.set_title(
                "Distribución de Z por algoritmo",
                fontsize=FS_TITULO,
                fontweight="bold",
                color=TINTA,
                pad=12,
            )
        ax.set_ylabel("Z, función objetivo (millones de COP)", fontsize=FS_EJE)
        ax.yaxis.set_major_formatter(_FMT_MILLONES)
        _estilizar_ejes(ax, grid_axis="y")
        fig.tight_layout()
        destino.parent.mkdir(parents=True, exist_ok=True)
        fig.savefig(destino, dpi=300, bbox_inches="tight", facecolor="white")
        plt.close(fig)
    print(f"  ✓ boxplot_fitness.png -> {DEST_TESIS} y {DEST_PRESENTACION}")


def plot_pareto_quality_time(comparison_csv: Path) -> None:
    df = pd.read_csv(comparison_csv)
    fig, ax = plt.subplots(figsize=(9.5, 5.6))

    summary = (
        df.groupby("algorithm")
        .agg(z_mean=("z_value", "mean"), time_mean=("elapsed_seconds", "mean"))
        .reset_index()
    )
    summary["sort_key"] = summary["algorithm"].map(
        {a: i for i, a in enumerate(ALGO_ORDER)}
    )
    summary = summary.sort_values("sort_key")

    puntos = []
    for _, row in summary.iterrows():
        algo = row["algorithm"]
        x, y = float(row["time_mean"]), float(row["z_mean"]) / 1e6
        puntos.append((algo, x, y))
        ax.scatter(
            x,
            y,
            s=190,
            color=ALGO_COLORS.get(algo, "#666666"),
            zorder=5,
            edgecolors="white",
            linewidth=2.0,
        )

    ys = [p[2] for p in puntos]
    y_span = (max(ys) - min(ys)) or 1.0
    lxs = [np.log10(max(p[1], 1e-9)) for p in puntos]
    cluster_de = list(range(len(puntos)))
    for i in range(len(puntos)):
        for j in range(i):
            if abs(lxs[i] - lxs[j]) < 0.25 and abs(puntos[i][2] - puntos[j][2]) < 0.18 * y_span:
                cluster_de[i] = cluster_de[j]
                break

    por_cluster: dict[int, list[int]] = {}
    for i, c in enumerate(cluster_de):
        por_cluster.setdefault(c, []).append(i)

    posiciones_cluster = [
        (0, 13, "center", "bottom"),
        (-14, 0, "right", "center"),
        (0, -18, "center", "top"),
        (14, 0, "left", "center"),
    ]
    for indices in por_cluster.values():
        if len(indices) == 1:
            asignaciones = {indices[0]: (11, 5, "left", "bottom")}
        else:
            orden = sorted(indices, key=lambda i: -puntos[i][2])
            asignaciones = {
                i: posiciones_cluster[k % len(posiciones_cluster)]
                for k, i in enumerate(orden)
            }
        for i, (dx, dy, ha, va) in asignaciones.items():
            algo, x, y = puntos[i]
            ax.annotate(
                ALGO_LABELS_PLOT.get(algo, algo),
                xy=(x, y),
                xytext=(dx, dy),
                textcoords="offset points",
                ha=ha,
                va=va,
                fontsize=11.5,
                fontweight="bold",
                color=TINTA,
                zorder=6,
            )

    ax.set_xlabel("Tiempo medio de cómputo (s, escala logarítmica)", fontsize=FS_EJE)
    ax.set_ylabel("Beneficio medio Z (millones de COP)", fontsize=FS_EJE)
    ax.set_xscale("log")
    ax.yaxis.set_major_formatter(_FMT_MILLONES)
    ax.margins(x=0.14, y=0.14)
    _estilizar_ejes(ax, grid_axis="both")
    fig.tight_layout()
    _guardar_tesis(fig, "pareto_quality_time.png")


def plot_service_level_comparison(comparison_csv: Path) -> None:
    df = pd.read_csv(comparison_csv)
    fig, ax = plt.subplots(figsize=(9.2, 5.0))

    summary = (
        df.groupby("algorithm")["service_level"].agg(["mean", "std"]).reset_index()
    )
    summary["sort_key"] = summary["algorithm"].map(
        {a: i for i, a in enumerate(ALGO_ORDER)}
    )
    summary = summary.sort_values("sort_key")

    colors = [ALGO_COLORS.get(a, "#666666") for a in summary["algorithm"]]
    labels = [ALGO_LABELS_PLOT.get(a, a) for a in summary["algorithm"]]
    x = np.arange(len(labels))

    ax.bar(
        x,
        summary["mean"],
        yerr=summary["std"],
        width=0.56,
        color=colors,
        alpha=0.88,
        error_kw={"ecolor": "#555555", "capsize": 4, "elinewidth": 1.3},
        zorder=3,
    )
    for xi, media, desv in zip(x, summary["mean"], summary["std"].fillna(0.0)):
        ax.annotate(
            f"{media:.1f}%",
            xy=(xi, media + desv),
            xytext=(0, 5),
            textcoords="offset points",
            ha="center",
            va="bottom",
            fontsize=11,
            fontweight="bold",
            color=TINTA,
            zorder=4,
        )

    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=FS_TICK)
    ax.set_ylabel("Nivel de servicio (% de demanda satisfecha)", fontsize=FS_EJE)
    ax.set_ylim(0, 100)
    _estilizar_ejes(ax, grid_axis="y")
    fig.tight_layout()
    _guardar_tesis(fig, "service_level_comparison.png")


def plot_performance_profile(profile_csv: Path) -> None:
    df = pd.read_csv(profile_csv)
    fig, ax = plt.subplots(figsize=(10.5, 5.8))

    algos = [a for a in ALGO_ORDER if a in df["algorithm"].unique()]
    n_series = len(algos)
    for idx, algo in enumerate(algos):
        g = df[df["algorithm"] == algo].sort_values("tau")
        color = ALGO_COLORS.get(algo, "#666666")
        offset = 6 + int(idx * (24 / max(n_series, 1)))
        ax.plot(
            g["tau"].to_numpy(),
            g["rho"].to_numpy(),
            color=color,
            linewidth=2.5,
            marker="o",
            markersize=7.5,
            markevery=(offset, 26),
            markeredgecolor="white",
            markeredgewidth=1.0,
            label=ALGO_LABELS_PLOT.get(algo, algo),
            zorder=4,
        )

    ax.set_xlabel("Factor de desempeño τ (tiempo respecto al mejor por caso)", fontsize=FS_EJE)
    ax.set_ylabel("Fracción de casos con razón ≤ τ", fontsize=FS_EJE)
    ax.set_ylim(-0.02, 1.03)
    ax.set_xlim(left=1.0)
    _estilizar_ejes(ax, grid_axis="both")
    leg = ax.legend(
        fontsize=FS_LEYENDA,
        loc="lower right",
        frameon=True,
        framealpha=0.95,
        edgecolor="#CCCCCC",
        title="Algoritmo",
    )
    leg.get_title().set_fontsize(FS_LEYENDA)
    fig.tight_layout()
    _guardar_tesis(fig, "performance_profile.png", copy_to_pres=True)


def plot_convergence_profiles(conv_csv: Path) -> None:
    df = pd.read_csv(conv_csv)
    fig, ax = plt.subplots(figsize=(10.0, 5.4))

    for algo in [a for a in MH_ORDER if a in df["algorithm"].unique()]:
        g = df[df["algorithm"] == algo].sort_values("n_evaluations")
        x = g["n_evaluations"].to_numpy(dtype=float)
        m = g["mean_norm_z"].to_numpy(dtype=float)
        s = g["std_norm_z"].to_numpy(dtype=float)
        color = ALGO_COLORS[algo]
        ax.plot(x, m, color=color, linewidth=2.4, label=ALGO_LABELS_PLOT[algo])
        ax.fill_between(
            x,
            np.clip(m - s, 0.0, 1.02),
            np.clip(m + s, 0.0, 1.02),
            color=color,
            alpha=0.16,
        )

    ax.set_xlabel("Evaluaciones de la función objetivo", fontsize=FS_EJE)
    ax.set_ylabel("Convergencia normalizada (media ± DE)", fontsize=FS_EJE)
    ax.set_ylim(0.0, 1.04)
    _estilizar_ejes(ax, grid_axis="both")
    leg = ax.legend(
        fontsize=FS_LEYENDA,
        loc="lower right",
        frameon=True,
        framealpha=0.95,
        edgecolor="#CCCCCC",
        title="Algoritmo",
    )
    leg.get_title().set_fontsize(FS_LEYENDA)
    fig.tight_layout()
    _guardar_tesis(fig, "convergence_profiles.png")


def plot_complexity_loglog(scaling_csv: Path, fit_csv: Path) -> None:
    scaling = pd.read_csv(scaling_csv)
    fit = pd.read_csv(fit_csv).set_index("algorithm")
    fig, ax = plt.subplots(figsize=(10.5, 5.8))

    algos = [a for a in ALGO_ORDER if a in scaling["algorithm"].unique()]
    for algo in algos:
        g = scaling[scaling["algorithm"] == algo].sort_values("complexity")
        color = ALGO_COLORS.get(algo, "#666666")
        etiqueta = ALGO_LABELS_PLOT.get(algo, algo)
        if algo in fit.index and pd.notna(fit.loc[algo, "k"]):
            etiqueta = f"{etiqueta} (k={fit.loc[algo, 'k']:.2f})"
        ax.plot(
            g["complexity"].to_numpy(),
            g["elapsed_mean"].to_numpy(),
            color=color,
            linewidth=2.5,
            marker="o",
            markersize=7.5,
            markeredgecolor="white",
            markeredgewidth=1.0,
            label=etiqueta,
            zorder=4,
        )

    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlabel("Dimensión del problema n = n_p · n_t · n_ω (escala log)", fontsize=FS_EJE)
    ax.set_ylabel("Tiempo medio de cómputo (s, escala log)", fontsize=FS_EJE)
    _estilizar_ejes(ax, grid_axis="both")
    leg = ax.legend(
        fontsize=FS_LEYENDA - 0.5,
        loc="upper left",
        frameon=True,
        framealpha=0.95,
        edgecolor="#CCCCCC",
        ncol=2,
        columnspacing=1.2,
        title="Algoritmo (exponente empírico k en T ≈ a·nᵏ)",
    )
    leg.get_title().set_fontsize(FS_LEYENDA - 0.5)
    fig.tight_layout()
    _guardar_tesis(fig, "complexity_loglog_scaling.png", copy_to_pres=True)


def plot_diversity_profiles(div_csv: Path) -> None:
    df = pd.read_csv(div_csv)
    fig, ax = plt.subplots(figsize=(10.0, 5.3))

    for algo in [a for a in ["ga", "ga_sa", "de"] if a in df["algorithm"].unique()]:
        g = df[df["algorithm"] == algo].sort_values("iteration")
        x = g["iteration"].to_numpy(dtype=float)
        m = g["diversity_mean"].to_numpy(dtype=float)
        s = g["diversity_std"].to_numpy(dtype=float)
        color = ALGO_COLORS[algo]
        ax.plot(x, m, color=color, linewidth=2.4, label=ALGO_LABELS_PLOT[algo])
        ax.fill_between(x, np.maximum(0.0, m - s), m + s, color=color, alpha=0.16)

    ax.axhline(
        0.05,
        color="#444444",
        linestyle="--",
        linewidth=1.3,
        label="Umbral de convergencia prematura (0.05)",
    )
    ax.set_xlabel("Generación / iteración", fontsize=FS_EJE)
    ax.set_ylabel("Diversidad poblacional promedio", fontsize=FS_EJE)
    _estilizar_ejes(ax, grid_axis="both")
    ax.legend(
        fontsize=FS_LEYENDA - 0.5,
        loc="upper right",
        frameon=True,
        framealpha=0.95,
        edgecolor="#CCCCCC",
    )
    fig.tight_layout()
    _guardar_tesis(fig, "diversity_profiles.png")


def plot_cprofile_breakdown(cprofile_csv: Path) -> None:
    df = pd.read_csv(cprofile_csv)
    df["order"] = df["algorithm"].map({a: i for i, a in enumerate(MH_ORDER)})
    df = df.sort_values("order")

    categories = [
        ("decoder", "Decodificador greedy", "#0072B2"),
        ("objective", "Evaluación de objetivo", "#56B4E9"),
        ("operators", "Operadores de variación", "#009E73"),
        ("selection", "Selección", "#E69F00"),
        ("local_search", "Búsqueda local (SA)", "#CC79A7"),
        ("other", "Otros (gestión / NumPy)", "#7F8C8D"),
    ]

    fig, ax = plt.subplots(figsize=(9.6, 5.2))
    x = np.arange(len(df))
    bottom = np.zeros(len(df))
    for key, label_es, color in categories:
        vals = df[f"{key}_pct"].to_numpy(dtype=float)
        ax.bar(
            x,
            vals,
            bottom=bottom,
            width=0.52,
            label=label_es,
            color=color,
            edgecolor="white",
            linewidth=0.6,
        )
        bottom += vals

    for xi, dec_val in zip(x, df["decoder_pct"].to_numpy(dtype=float)):
        ax.text(
            xi,
            dec_val / 2,
            f"{dec_val:.1f}%",
            ha="center",
            va="center",
            fontsize=11,
            fontweight="bold",
            color="white",
        )

    ax.set_xticks(x)
    ax.set_xticklabels([ALGO_LABELS_PLOT.get(a, a) for a in df["algorithm"]], fontsize=FS_TICK)
    ax.set_ylabel("Porcentaje de tiempo de CPU (self-time, %)", fontsize=FS_EJE)
    ax.set_ylim(0, 104)
    _estilizar_ejes(ax, grid_axis="y")
    ax.legend(
        fontsize=10.5,
        loc="upper center",
        bbox_to_anchor=(0.5, 1.15),
        ncol=3,
        frameon=True,
        framealpha=0.95,
        edgecolor="#CCCCCC",
    )
    fig.tight_layout()
    _guardar_tesis(fig, "cprofile_component_breakdown.png")


def main() -> None:
    results = Path("experiments/results")
    complexity = results / "complexity"

    comparison_csv = results / "comparison.csv"
    profile_csv = complexity / "performance_profile.csv"
    conv_csv = complexity / "convergence_profiles.csv"
    scaling_csv = complexity / "complexity_scaling_by_size.csv"
    fit_csv = complexity / "complexity_exponent_fit.csv"
    div_csv = complexity / "diversity_profiles.csv"
    cprofile_csv = complexity / "cprofile_component_breakdown.csv"

    faltantes = [
        str(p)
        for p in (
            comparison_csv,
            profile_csv,
            conv_csv,
            scaling_csv,
            fit_csv,
            div_csv,
            cprofile_csv,
        )
        if not p.exists()
    ]
    if faltantes:
        print("ERROR: faltan CSV de entrada:")
        for f in faltantes:
            print(f"  - {f}")
        sys.exit(1)

    print("Regenerando figuras v1 y de complejidad para tesis y presentación...")
    plot_boxplot_fitness(comparison_csv)
    plot_pareto_quality_time(comparison_csv)
    plot_service_level_comparison(comparison_csv)
    plot_performance_profile(profile_csv)
    plot_convergence_profiles(conv_csv)
    plot_complexity_loglog(scaling_csv, fit_csv)
    plot_diversity_profiles(div_csv)
    plot_cprofile_breakdown(cprofile_csv)
    print("Listo.")


if __name__ == "__main__":
    main()
