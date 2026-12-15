"""Pruebas de rúbrica oral estructurada de 3 minutos."""

from __future__ import annotations

from pathlib import Path

from oral_eval_kit.oral_rubric import evaluate_oral_rubrics

ROOT = Path(__file__).resolve().parents[1]


def test_structured_oral_rubric_beats_fluency_impression() -> None:
    res = evaluate_oral_rubrics(ROOT / "data" / "oral_defense_cases.json")
    assert res["n_cases"] == 30

    imp = res["strategies"]["unstructured_impression"]
    rub = res["strategies"]["structured_3min_oral_rubric"]
    assert rub["accuracy"] > imp["accuracy"]
    assert rub["fpr"] <= imp["fpr"]
    assert rub["recall"] == 1.0
    assert rub["fpr"] == 0.0
