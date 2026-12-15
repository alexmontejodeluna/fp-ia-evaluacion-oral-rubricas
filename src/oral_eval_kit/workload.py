"""Módulo 3: Modelo determinista de carga horaria docente en defensas orales."""

from __future__ import annotations

import json
from pathlib import Path


def evaluate_faculty_workload(workload_path: Path) -> dict:
    """Compare full 15-min oral vs 3-min triaged micro-defense for 30 students x 3 deliverables."""
    p = json.loads(workload_path.read_text(encoding="utf-8"))
    n_students = int(p["students_per_cohort"])
    n_deliv = int(p["deliverables_per_trimester"])
    total_sub = n_students * n_deliv

    full_hours = round((total_sub * int(p["full_oral_minutes_per_submission"])) / 60.0, 2)
    triaged_base_mins = total_sub * int(p["micro_defense_minutes_per_submission"])
    escalated_count = round(total_sub * float(p["deep_dive_escalation_share"]))
    escalated_mins = escalated_count * int(p["deep_dive_extra_minutes"])
    triaged_hours = round((triaged_base_mins + escalated_mins) / 60.0, 2)

    saved_hours = round(full_hours - triaged_hours, 2)
    saved_pct = round((saved_hours / full_hours) * 100.0, 2)

    return {
        "students_per_cohort": n_students,
        "deliverables_per_trimester": n_deliv,
        "total_submissions": total_sub,
        "escalated_deep_dives": escalated_count,
        "full_15min_individual_oral_hours": full_hours,
        "triaged_3min_micro_defense_hours": triaged_hours,
        "faculty_hours_saved": saved_hours,
        "workload_reduction_pct": saved_pct,
        "cohort_oral_coverage_pct": 100.0,
    }
