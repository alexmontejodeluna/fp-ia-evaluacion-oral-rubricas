"""Alejandro Montejo de Luna. Comprobación por enumeración independiente."""
import json
import unittest
from functools import lru_cache
from pathlib import Path
from turnos.planificar import catalogue, example, page, plan

BASE = Path(__file__).resolve().parents[1]


@lru_cache(None)
def splits(n, parts):
    if parts == 1:
        return ((n,),)
    return tuple((i,) + tail for i in range(n + 1) for tail in splits(n - i, parts - 1))


def feasible(slots, cap, gap, ready):
    """Enumera distribuciones de las seis ampliaciones entre las clases restantes.

    Para cada distribución se colocan primero todas las defensas que caben
    en cada clase. Posponer una defensa no libera ninguna ampliación antes.
    """
    if slots <= 2:
        return False
    for extra in splits(6, slots - 2):
        pending = max(0, 30 - 2 * (cap // (3 + gap)))
        spent = 0
        for y in extra:
            free = cap - y * (8 + gap)
            if free < 0:
                break
            pending = max(0, pending - free // (3 + gap))
            spent += y
            if pending and spent > ready:
                break
        else:
            if not pending:
                return True
    return False


class Timetable(unittest.TestCase):
    def test_artifacts(self):
        self.assertEqual((BASE / "docs/index.html").read_text(encoding="utf-8"), page())
        self.assertEqual(json.loads((BASE / "turnos/ejemplo.json").read_text(encoding="utf-8")),
                         json.loads(json.dumps(example())))

    def test_published_case(self):
        self.assertEqual(plan(44, 1, 0), ((11, 0), (11, 0), (8, 1), (0, 4), (0, 1)))
        self.assertEqual(plan(44, 1, 2), ((11, 0), (11, 0), (6, 2), (2, 4)))
        self.assertEqual(len(plan(44, 1, 1)), 5)
        self.assertEqual(len(plan(45, 1, 0)), 4)
        self.assertEqual((example()["net"], example()["total"]), (138, 174))

    def test_all_settings(self):
        self.assertEqual(len(catalogue()), 546)
        for key, rows in catalogue().items():
            c, t, r = map(int, key.split("-"))
            first = reviews = 0
            for index, (x, y) in enumerate(rows):
                self.assertTrue(x >= 0 and y >= 0 and x + y > 0)
                self.assertLessEqual(x * (3 + t) + y * (8 + t), c)
                first += x
                reviews += y
                if index < 2:
                    self.assertEqual(y, 0)
                if first < 30:
                    self.assertLessEqual(reviews, r)
            self.assertEqual((first, reviews), (30, 6))
            self.assertFalse(feasible(len(rows) - 1, c, t, r), key)

    def test_example_for_the_oral_defense(self):
        cases = [(92,1), (83,0), (74,1), (65,1), (39,0), (24,1)]
        for cutoff, counts in [(80, (1, 1, 3)), (60, (3, 1, 1))]:
            self.assertEqual((sum(p >= cutoff and y == 1 for p,y in cases),
                              sum(p >= cutoff and y == 0 for p,y in cases),
                              sum(p < cutoff and y == 1 for p,y in cases)), counts)

    def test_invalid_inputs(self):
        for args in [(61,1,1), (34,0,0), (45,-1,1), (45,2,7), (44,1,0.5)]:
            with self.assertRaises(ValueError):
                plan(*args)
