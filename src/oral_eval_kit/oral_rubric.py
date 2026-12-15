"""Módulo 2: Rúbrica estructurada de micro-defensa oral de 3 minutos frente a impresión fluida."""

from __future__ import annotations

import json
from pathlib import Path

from oral_eval_kit.task_auditor import _score_binary


def evaluate_oral_rubrics(cases_path: Path) -> dict:
    """Compare unstructured fluency impression vs 3-check artifact-grounded oral rubric."""
    payload = json.loads(cases_path.read_text(encoding="utf-8"))
    fluency_cut = int(payload["fluency_pass_threshold"])
    min_pts = int(payload["structured_pass_min_points"])
    cases: list[dict] = payload["cases"]

    y_uncomprehended = [bool(c["uncomprehended_copy_paste"]) for c in cases]
    # Unstructured interviewer penalizes nervous speakers (< fluency_cut) and misses fluent bluffers
    pred_unstructured = [int(c["verbal_fluency_score"]) < fluency_cut for c in cases]

    pred_structured: list[bool] = []
    for c in cases:
        total_pts = (
            int(c["q1_own_design_decision_pts"])
            + int(c["q2_live_param_change_prediction_pts"])
            + int(c["q3_failure_limitation_audit_pts"])
        )
        pred_structured.append(total_pts < min_pts)

    return {
        "n_cases": len(cases),
        "n_authentic": sum(1 for u in y_uncomprehended if not u),
        "n_uncomprehended": sum(1 for u in y_uncomprehended if u),
        "min_structured_points": min_pts,
        "strategies": {
            "unstructured_impression": _score_binary(y_uncomprehended, pred_unstructured),
            "structured_3min_oral_rubric": _score_binary(y_uncomprehended, pred_structured),
        },
    }
