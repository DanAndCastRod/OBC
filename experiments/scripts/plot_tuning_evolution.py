"""
Genera gráfica comparativa de evolución de calibración (Optuna/TPE) a partir
de los historiales JSON en experiments/results/tuning/.

Uso:
    python experiments/scripts/plot_tuning_evolution.py \
        --results-dir experiments/results/tuning \
        --thesis-output tesis/figuras/tuning_evolution_comparison.png
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import matplotlib
import numpy as np

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

TINTA = "#1a1a1a"
ALGO_ORDER = ["ga", "sa", "de", "ga_sa"]
ALGO_LABELS = {"ga": "GA", "sa": "SA", "de": "DE", "ga_sa": "GA-SA"}
ALGO_COLORS = {
    "ga": "#0072B2",
    "sa": "#E69F00",
    "de": "#009E73",
    "ga_sa": "#CC79A7",
}
_FMT_MILLONES = FuncFormatter(lambda v, _pos: f"{v:,.1f}")


def load_histories(results_dir: Path) -> dict[str, dict]:
    histories = {}
    for path in sorted(results_dir.glob("tuning_*_history.json")):
        with open(path, "r", encoding="utf-8") as f:
            payload = json.load(f)
        algo = payload.get("algorithm")
        if algo:
            histories[algo] = payload
    return histories


def plot_comparison(
    histories: dict[str, dict],
    output_path: Path,
    show_title: bool = True,
) -> None:
    fig, ax = plt.subplots(figsize=(9.5, 5.2), dpi=300)
    algos = [a for a in ALGO_ORDER if a in histories] + [
        a for a in histories if a not in ALGO_ORDER
    ]
    for algo in algos:
        hist = histories[algo]
        xs = hist.get("trial_numbers", [])
        ys = np.asarray(hist.get("best_so_far", []), dtype=float) / 1e6
        ax.plot(
            xs,
            ys,
            linewidth=2.4,
            marker="o",
            markersize=4.5,
            markevery=max(1, len(xs) // 10),
            color=ALGO_COLORS.get(algo, "#555555"),
            label=ALGO_LABELS.get(algo, algo.upper().replace("_", "-")),
        )

    if show_title:
        ax.set_title(
            "Evolución del mejor fitness durante la calibración (Optuna/TPE)",
            fontsize=14,
            fontweight="bold",
            color=TINTA,
            pad=10,
        )
    ax.set_xlabel("Iteración de calibración (trial)", fontsize=12.5, color=TINTA)
    ax.set_ylabel(
        "Mejor fitness promedio (millones de COP)", fontsize=12.5, color=TINTA
    )
    ax.yaxis.set_major_formatter(_FMT_MILLONES)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(alpha=0.25, linewidth=0.8, color="#999999")
    ax.set_axisbelow(True)
    ax.tick_params(labelsize=11.5, colors=TINTA)
    ax.legend(
        fontsize=11.5,
        loc="lower right",
        frameon=True,
        framealpha=0.95,
        edgecolor="#CCCCCC",
        title="Algoritmo",
        title_fontsize=11.5,
    )
    fig.tight_layout()
    output_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(output_path, dpi=300, facecolor="white", bbox_inches="tight")
    plt.close(fig)


def main() -> None:
    parser = argparse.ArgumentParser(description="Plot tuning evolution comparison")
    parser.add_argument(
        "--results-dir",
        type=str,
        default="experiments/results/tuning",
    )
    parser.add_argument(
        "--thesis-output",
        type=str,
        default="tesis/figuras/tuning_evolution_comparison.png",
    )
    args = parser.parse_args()

    results_dir = Path(args.results_dir)
    results_dir.mkdir(parents=True, exist_ok=True)
    histories = load_histories(results_dir)
    if not histories:
        raise FileNotFoundError(
            f"No se encontraron archivos tuning_*_history.json en {results_dir}"
        )

    output_path = results_dir / "tuning_evolution_comparison.png"
    plot_comparison(histories, output_path, show_title=True)
    print(f"Gráfica guardada en: {output_path}")

    if args.thesis_output:
        thesis_path = Path(args.thesis_output)
        plot_comparison(histories, thesis_path, show_title=False)
        print(f"Gráfica de tesis (sin título redundante) guardada en: {thesis_path}")


if __name__ == "__main__":
    main()
