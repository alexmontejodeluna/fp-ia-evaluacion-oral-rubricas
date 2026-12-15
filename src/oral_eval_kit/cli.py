"""CLI reproducible para fp-ia-evaluacion-oral-rubricas."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

from oral_eval_kit.charts import render_overview_chart
from oral_eval_kit.oral_rubric import evaluate_oral_rubrics
from oral_eval_kit.task_auditor import evaluate_task_auditors
from oral_eval_kit.workload import evaluate_faculty_workload

ROOT = Path(__file__).resolve().parents[2]
RESULTS_PATH = ROOT / "results" / "metrics.json"
CHART_PATH = ROOT / "assets" / "authentic_eval_overview.png"


def compute_all_metrics(root: Path = ROOT) -> dict:
    d_dir = root / "data"
    return {
        "workshop": "Evaluación Auténtica y Micro-Defensas Orales de 3 Minutos (6 horas)",
        "synthetic_disclaimer": "100% synthetic assignment prompts, oral defense simulations, and deterministic classroom workload model (seed=20261215).",
        "module1_tasks": evaluate_task_auditors(d_dir / "task_prompts.json"),
        "module2_oral": evaluate_oral_rubrics(d_dir / "oral_defense_cases.json"),
        "module3_workload": evaluate_faculty_workload(d_dir / "faculty_workload.json"),
    }


def cmd_build_fixtures(_: argparse.Namespace) -> int:
    if str(ROOT) not in sys.path:
        sys.path.insert(0, str(ROOT))
    from scripts.build_eval_fixtures import build_all

    print(json.dumps(build_all(), indent=2, ensure_ascii=False))
    return 0


def cmd_run_benchmark(_: argparse.Namespace) -> int:
    metrics = compute_all_metrics(ROOT)
    RESULTS_PATH.parent.mkdir(parents=True, exist_ok=True)
    RESULTS_PATH.write_text(json.dumps(metrics, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    render_overview_chart(metrics, CHART_PATH)
    print(f"Saved metrics -> {RESULTS_PATH}")
    print(f"Saved chart   -> {CHART_PATH}")
    return 0


def cmd_verify_saved(_: argparse.Namespace) -> int:
    if not RESULTS_PATH.exists():
        print(f"Missing saved benchmark file: {RESULTS_PATH}", file=sys.stderr)
        return 1
    saved = json.loads(RESULTS_PATH.read_text(encoding="utf-8"))
    fresh = compute_all_metrics(ROOT)
    if saved != fresh:
        print("MISMATCH between results/metrics.json and fresh execution!", file=sys.stderr)
        return 1
    print("OK: saved deterministic metrics match fresh execution 100%.")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="oral-eval-kit", description="Authentic Assessment & 3-Min Oral Defense CLI")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("build-fixtures")
    sub.add_parser("run-benchmark")
    sub.add_parser("verify-saved")

    args = parser.parse_args(argv)
    if args.command == "build-fixtures":
        return cmd_build_fixtures(args)
    if args.command == "run-benchmark":
        return cmd_run_benchmark(args)
    if args.command == "verify-saved":
        return cmd_verify_saved(args)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
