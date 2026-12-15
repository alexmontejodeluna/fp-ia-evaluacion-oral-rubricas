"""Visualización limpia en fondo blanco de evaluación auténtica y micro-defensas orales."""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def render_overview_chart(metrics: dict, out_path: Path) -> Path:
    """Render 3-panel white-background summary PNG dynamically from metrics.json."""
    out_path.parent.mkdir(parents=True, exist_ok=True)
    plt.rcParams.update(
        {
            "font.family": "DejaVu Sans",
            "axes.edgecolor": "#cbd5e1",
            "axes.linewidth": 0.9,
        }
    )

    fig, axes = plt.subplots(1, 3, figsize=(15.6, 5.2), dpi=300, facecolor="#ffffff")
    fig.subplots_adjust(top=0.80, bottom=0.19, left=0.055, right=0.975, wspace=0.28)

    # Panel 1: Task prompt resilience audit
    ax1 = axes[0]
    ax1.set_facecolor("#ffffff")
    t1 = metrics["module1_tasks"]["strategies"]
    labels1 = ["Solo conteo\npalabras", "Auditor 5 reglas\nautenticidad"]
    rec1 = [t1["word_count_baseline"]["recall"] * 100.0, t1["authentic_task_auditor"]["recall"] * 100.0]
    f1_1 = [t1["word_count_baseline"]["f1"] * 100.0, t1["authentic_task_auditor"]["f1"] * 100.0]
    x1 = np.arange(len(labels1))
    w1 = 0.34
    b1r = ax1.bar(x1 - w1 / 2, rec1, width=w1, label="Recall (%)", color="#64748b", zorder=3)
    b1f = ax1.bar(x1 + w1 / 2, f1_1, width=w1, label="F1 (%)", color="#0f766e", zorder=3)
    ax1.set_xticks(x1)
    ax1.set_xticklabels(labels1, fontsize=9)
    ax1.set_ylim(0, 122)
    ax1.set_ylabel("Detección de tareas vulnerables (%)", fontsize=9.1, fontweight="bold", color="#1e293b")
    ax1.set_title("1. Auditoría de enunciados (n=24)\n12 auténticas · 12 copiables", fontsize=10.3, fontweight="bold", color="#0f172a", pad=10)
    ax1.grid(axis="y", linestyle="--", alpha=0.35, zorder=0)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)
    ax1.legend(loc="upper left", frameon=False, fontsize=8.3)
    for bar, val in zip(b1r, rec1):
        ax1.text(bar.get_x() + bar.get_width() / 2, val + 2.5, f"{val:.1f}%", ha="center", va="bottom", fontsize=8.5, fontweight="bold", color="#334155")
    for bar, val in zip(b1f, f1_1):
        ax1.text(bar.get_x() + bar.get_width() / 2, val + 2.5, f"{val:.1f}%", ha="center", va="bottom", fontsize=8.5, fontweight="bold", color="#115e59")

    # Panel 2: Structured 3-min oral rubric vs impression
    ax2 = axes[1]
    ax2.set_facecolor("#ffffff")
    o2 = metrics["module2_oral"]["strategies"]
    labels2 = ["Impresión\nsin guion", "Rúbrica oral 3'\n(3 evidencias)"]
    acc2 = [o2["unstructured_impression"]["accuracy"] * 100.0, o2["structured_3min_oral_rubric"]["accuracy"] * 100.0]
    fpr2 = [o2["unstructured_impression"]["fpr"] * 100.0, o2["structured_3min_oral_rubric"]["fpr"] * 100.0]
    x2 = np.arange(len(labels2))
    w2 = 0.34
    b2a = ax2.bar(x2 - w2 / 2, acc2, width=w2, label="Acierto global (%)", color="#2563eb", zorder=3)
    b2f = ax2.bar(x2 + w2 / 2, fpr2, width=w2, label="Falsa alarma en nerviosos", color="#dc2626", zorder=3)
    ax2.set_xticks(x2)
    ax2.set_xticklabels(labels2, fontsize=9)
    ax2.set_ylim(0, 122)
    ax2.set_ylabel("Porcentaje (%, n=30 casos)", fontsize=9.1, fontweight="bold", color="#1e293b")
    ax2.set_title("2. Micro-defensa oral (n=30)\nSesgo de fluidez vs evidencia", fontsize=10.3, fontweight="bold", color="#0f172a", pad=10)
    ax2.grid(axis="y", linestyle="--", alpha=0.35, zorder=0)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)
    ax2.legend(loc="upper center", frameon=False, fontsize=8.0)
    for bar, val in zip(b2a, acc2):
        ax2.text(bar.get_x() + bar.get_width() / 2, val + 2.5, f"{val:.1f}%", ha="center", va="bottom", fontsize=8.5, fontweight="bold", color="#1e3a8a")
    for bar, val in zip(b2f, fpr2):
        ax2.text(bar.get_x() + bar.get_width() / 2, val + 2.5, f"{val:.1f}%", ha="center", va="bottom", fontsize=8.5, fontweight="bold", color="#991b1b")

    # Panel 3: Faculty workload hours (30 students x 3 deliverables)
    ax3 = axes[2]
    ax3.set_facecolor("#ffffff")
    w3_m = metrics["module3_workload"]
    labels3 = ["Oral largo\n(15 min/entrega)", "Micro-defensa 3'\n+ 20% triaje 8'"]
    hrs3 = [w3_m["full_15min_individual_oral_hours"], w3_m["triaged_3min_micro_defense_hours"]]
    bars3 = ax3.bar(labels3, hrs3, color=["#f59e0b", "#0f766e"], width=0.50, zorder=3)
    max_y3 = max(hrs3) * 1.24
    ax3.set_ylim(0, max_y3)
    ax3.set_ylabel("Horas docentes por trimestre", fontsize=9.1, fontweight="bold", color="#1e293b")
    ax3.set_title("3. Carga docente (30 × 3 = 90)\n100 % cobertura oral del grupo", fontsize=10.3, fontweight="bold", color="#0f172a", pad=10)
    ax3.grid(axis="y", linestyle="--", alpha=0.35, zorder=0)
    ax3.spines["top"].set_visible(False)
    ax3.spines["right"].set_visible(False)
    for bar, val in zip(bars3, hrs3):
        ax3.text(bar.get_x() + bar.get_width() / 2, val + max_y3 * 0.025, f"{val:.1f} h", ha="center", va="bottom", fontsize=9.2, fontweight="bold", color="#0f172a")

    fig.suptitle(
        "Evaluación Auténtica y Micro-Defensas Orales de 3 Minutos · Datos y simulación 100 % sintéticos",
        fontsize=11.8,
        fontweight="bold",
        color="#0f172a",
        y=0.955,
    )
    fig.text(
        0.5,
        0.03,
        f"Enunciados: 100% F1 | Rúbrica 3': {acc2[0]:.1f}% -> {acc2[1]:.1f}% acierto ({fpr2[0]:.1f}% -> {fpr2[1]:.1f}% falsa alarma) | Carga: −{w3_m['workload_reduction_pct']:.2f}% ({hrs3[0]:.1f} h -> {hrs3[1]:.1f} h)",
        ha="center",
        fontsize=8.5,
        color="#475569",
    )

    fig.savefig(out_path, dpi=300, facecolor="#ffffff")
    plt.close(fig)
    return out_path
