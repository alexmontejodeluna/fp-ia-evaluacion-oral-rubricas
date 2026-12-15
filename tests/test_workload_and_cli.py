"""Pruebas de carga docente y CLI verify-saved."""

from __future__ import annotations

from pathlib import Path

from oral_eval_kit.cli import main
from oral_eval_kit.workload import evaluate_faculty_workload

ROOT = Path(__file__).resolve().parents[1]


def test_triaged_workload_cuts_hours_over_65_pct() -> None:
    res = evaluate_faculty_workload(ROOT / "data" / "faculty_workload.json")
    assert res["total_submissions"] == 90
    assert res["full_15min_individual_oral_hours"] == 22.5
    assert res["triaged_3min_micro_defense_hours"] == 6.9
    assert res["workload_reduction_pct"] > 65.0
    assert main(["verify-saved"]) == 0
