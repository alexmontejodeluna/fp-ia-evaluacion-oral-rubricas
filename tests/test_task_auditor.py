"""Pruebas de auditoría de enunciados auténticos."""

from __future__ import annotations

from pathlib import Path

from oral_eval_kit.task_auditor import evaluate_task_auditors

ROOT = Path(__file__).resolve().parents[1]


def test_authentic_task_auditor_beats_word_count() -> None:
    res = evaluate_task_auditors(ROOT / "data" / "task_prompts.json")
    assert res["n_tasks"] == 24
    assert res["n_vulnerable"] == 12

    base = res["strategies"]["word_count_baseline"]
    auth = res["strategies"]["authentic_task_auditor"]
    assert base["tp"] == 2
    assert auth["tp"] == 12
    assert auth["fp"] == 0
    assert auth["recall"] == 1.0
    assert auth["f1"] == 1.0
