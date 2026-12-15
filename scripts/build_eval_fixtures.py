"""Generador determinista (seed=20261215) de fixtures 100 % sintéticos para evaluación oral."""

from __future__ import annotations

import json
from pathlib import Path
import random

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
SEED = 20261215


def build_task_prompts(rng: random.Random) -> dict:
    """Create 24 synthetic assignment specs (12 resilient authentic + 12 copy-paste vulnerable)."""
    tasks: list[dict] = []
    for i in range(1, 13):
        tasks.append(
            {
                "task_id": f"TASK-OK-{i:02d}",
                "word_count": rng.randint(110, 210),
                "has_unique_seed_or_dataset": True,
                "requires_failure_audit": True,
                "includes_3min_oral_traceability": True,
                "requires_tradeoff_justification": True,
                "is_vulnerable_expected": False,
                "defect_type": "resilient_authentic",
            }
        )

    defects = [
        ("under_min_words", {"word_count": 28, "has_unique_seed_or_dataset": False}),
        ("under_min_words", {"word_count": 35, "requires_failure_audit": False}),
        ("missing_unique_dataset_seed", {"has_unique_seed_or_dataset": False}),
        ("missing_unique_dataset_seed", {"has_unique_seed_or_dataset": False}),
        ("missing_unique_dataset_seed", {"has_unique_seed_or_dataset": False}),
        ("missing_failure_audit", {"requires_failure_audit": False}),
        ("missing_failure_audit", {"requires_failure_audit": False}),
        ("missing_failure_audit", {"requires_failure_audit": False}),
        ("missing_oral_traceability", {"includes_3min_oral_traceability": False}),
        ("missing_oral_traceability", {"includes_3min_oral_traceability": False}),
        ("missing_tradeoff_defense", {"requires_tradeoff_justification": False}),
        ("missing_tradeoff_defense", {"requires_tradeoff_justification": False}),
    ]
    for j, (reason, ov) in enumerate(defects, start=1):
        rec = {
            "task_id": f"TASK-VULN-{j:02d}",
            "word_count": rng.randint(95, 190),
            "has_unique_seed_or_dataset": True,
            "requires_failure_audit": True,
            "includes_3min_oral_traceability": True,
            "requires_tradeoff_justification": True,
            "is_vulnerable_expected": True,
            "defect_type": reason,
        }
        rec.update(ov)
        tasks.append(rec)

    rng.shuffle(tasks)
    payload = {
        "synthetic_disclaimer": "100% synthetic assignment design specs (seed=20261215).",
        "min_words_baseline": 40,
        "tasks": tasks,
    }
    (DATA_DIR / "task_prompts.json").write_text(
        json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    return {"tasks": len(tasks), "authentic": 12, "vulnerable": 12}


def build_oral_defense_cases(rng: random.Random) -> dict:
    """Create 30 synthetic 3-min oral defense simulations (15 authentic + 15 uncomprehended copy-paste)."""
    cases: list[dict] = []

    # 15 truly authentic students (including 5 nervous/hesitant speakers who genuinely coded the lab)
    for i in range(1, 16):
        nervous = i > 10
        cases.append(
            {
                "case_id": f"ORAL-AUTH-{i:02d}",
                "uncomprehended_copy_paste": False,
                "verbal_fluency_score": rng.randint(35, 58) if nervous else rng.randint(72, 95),
                # Structured rubric checks (0-2 pts each, max 6; pass threshold >= 4)
                "q1_own_design_decision_pts": 2 if i % 3 else 1,
                "q2_live_param_change_prediction_pts": 2,
                "q3_failure_limitation_audit_pts": 1 if nervous and i == 15 else 2,
            }
        )

    # 15 uncomprehended copy-paste submissions (including 6 fluent/confident speakers)
    for j in range(1, 16):
        fluent_bluffer = j <= 6
        cases.append(
            {
                "case_id": f"ORAL-BLIND-{j:02d}",
                "uncomprehended_copy_paste": True,
                "verbal_fluency_score": rng.randint(74, 96) if fluent_bluffer else rng.randint(30, 62),
                "q1_own_design_decision_pts": 1 if fluent_bluffer else 0,
                "q2_live_param_change_prediction_pts": 1 if j in {1, 2} else 0,
                "q3_failure_limitation_audit_pts": 1 if j in {3, 4} else 0,
            }
        )

    rng.shuffle(cases)
    payload = {
        "synthetic_disclaimer": "100% synthetic oral micro-defense response profiles modeling fluency halo bias (zero real students).",
        "fluency_pass_threshold": 65,
        "structured_pass_min_points": 4,
        "cases": cases,
    }
    (DATA_DIR / "oral_defense_cases.json").write_text(
        json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    return {"cases": len(cases), "authentic": 15, "uncomprehended": 15}


def build_faculty_workload() -> dict:
    """Create deterministic trimester workload parameters for 30 students x 3 deliverables."""
    payload = {
        "synthetic_disclaimer": "Deterministic classroom workload comparison model (30 students x 3 deliverables).",
        "students_per_cohort": 30,
        "deliverables_per_trimester": 3,
        "full_oral_minutes_per_submission": 15,
        "micro_defense_minutes_per_submission": 3,
        "deep_dive_escalation_share": 0.20,
        "deep_dive_extra_minutes": 8,
    }
    (DATA_DIR / "faculty_workload.json").write_text(
        json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    return {"total_submissions": 90}


def build_all() -> dict:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    rng = random.Random(SEED)
    return {
        "task_prompts": build_task_prompts(rng),
        "oral_defense": build_oral_defense_cases(rng),
        "faculty_workload": build_faculty_workload(),
    }


if __name__ == "__main__":
    print(json.dumps(build_all(), indent=2, ensure_ascii=False))
