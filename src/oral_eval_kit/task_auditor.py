"""Módulo 1: Auditor de diseño de tareas resistentes a copia directa con IA."""

from __future__ import annotations

import json
from pathlib import Path


def _score_binary(y_true: list[bool], y_pred: list[bool]) -> dict:
    tp = sum(1 for t, p in zip(y_true, y_pred) if t and p)
    fp = sum(1 for t, p in zip(y_true, y_pred) if not t and p)
    fn = sum(1 for t, p in zip(y_true, y_pred) if t and not p)
    tn = sum(1 for t, p in zip(y_true, y_pred) if not t and not p)
    recall = round(tp / (tp + fn), 4) if (tp + fn) else 0.0
    precision = round(tp / (tp + fp), 4) if (tp + fp) else 0.0
    fpr = round(fp / (fp + tn), 4) if (fp + tn) else 0.0
    acc = round((tp + tn) / len(y_true), 4) if y_true else 0.0
    f1 = round((2 * precision * recall) / (precision + recall), 4) if (precision + recall) else 0.0
    return {"tp": tp, "fp": fp, "fn": fn, "tn": tn, "accuracy": acc, "recall": recall, "precision": precision, "fpr": fpr, "f1": f1}


def evaluate_task_auditors(tasks_path: Path) -> dict:
    """Compare word-count baseline vs 5-rule authentic assignment auditor over 24 tasks."""
    payload = json.loads(tasks_path.read_text(encoding="utf-8"))
    min_words = int(payload["min_words_baseline"])
    tasks: list[dict] = payload["tasks"]

    y_vuln = [bool(t["is_vulnerable_expected"]) for t in tasks]
    pred_words = [int(t["word_count"]) < min_words for t in tasks]
    pred_auth = [
        not (
            int(t["word_count"]) >= min_words
            and bool(t["has_unique_seed_or_dataset"])
            and bool(t["requires_failure_audit"])
            and bool(t["includes_3min_oral_traceability"])
            and bool(t["requires_tradeoff_justification"])
        )
        for t in tasks
    ]

    return {
        "n_tasks": len(tasks),
        "n_authentic": sum(1 for v in y_vuln if not v),
        "n_vulnerable": sum(1 for v in y_vuln if v),
        "strategies": {
            "word_count_baseline": _score_binary(y_vuln, pred_words),
            "authentic_task_auditor": _score_binary(y_vuln, pred_auth),
        },
    }
