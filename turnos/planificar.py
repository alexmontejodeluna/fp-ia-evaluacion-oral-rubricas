"""Planificador de una entrega de IA. Alejandro Montejo de Luna."""
import json
from functools import lru_cache
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
SOURCE = json.loads((ROOT / "data/faculty_workload.json").read_text(encoding="utf-8"))
N = SOURCE["students_per_cohort"]
M = round(N * SOURCE["deep_dive_escalation_share"])
SHORT = SOURCE["micro_defense_minutes_per_submission"]
LONG = SOURCE["deep_dive_extra_minutes"]


@lru_cache(None)
def plan(capacity, change, ready):
    """Primero dos sesiones ordinarias. Cada fila es (defensas, ampliaciones)."""
    if any(type(x) is not int for x in (capacity, change, ready)):
        raise ValueError("Se necesitan minutos y casos enteros")
    if not (35 <= capacity <= 60 and 0 <= change <= 2 and 0 <= ready <= M):
        raise ValueError("Parámetros fuera del intervalo del laboratorio")
    d, a = SHORT + change, LONG + change
    count = min(N, capacity // d)
    second = min(N - count, capacity // d)
    if ready > count + second:
        raise ValueError("Faltan defensas anteriores")

    @lru_cache(None)
    def remaining(left, extra):
        if left == extra == 0:
            return ()
        best = None
        # Ante empates, adelantar tantas primeras defensas como sea posible.
        for x in range(min(left, capacity // d), -1, -1):
            bound = extra if x == left else max(0, ready - (M - extra))
            for y in range(min(bound, (capacity - x * d) // a), -1, -1):
                if not x + y:
                    continue
                candidate = ((x, y),) + remaining(left - x, extra - y)
                if best is None or len(candidate) < len(best):
                    best = candidate
        return best

    return ((count, 0), (second, 0)) + remaining(N - count - second, M)


def catalogue():
    return {f"{c}-{t}-{r}": plan(c, t, r) for c in range(35, 61)
            for t in range(3) for r in range(M + 1)}


def page():
    text = (HERE / "plantilla.html").read_text(encoding="utf-8")
    assert text.count("DATA_GOES_HERE") == 1
    return text.replace("DATA_GOES_HERE", json.dumps(catalogue(), separators=(",", ":")))


def example():
    return {"group": N, "extensions": M, "session": 50, "setup": 6,
            "defense": SHORT, "review": LONG, "turnover": 1,
            "net": N * SHORT + M * LONG, "total": N * (SHORT + 1) + M * (LONG + 1),
            "strict": plan(44, 1, 0), "flex": plan(44, 1, 2)}


if __name__ == "__main__":
    (ROOT / "docs").mkdir(exist_ok=True)
    (ROOT / "docs/index.html").write_text(page(), encoding="utf-8")
    (HERE / "ejemplo.json").write_text(json.dumps(example(), indent=2) + "\n", encoding="utf-8")
    print(json.dumps(example()))
