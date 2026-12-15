# Kit de Evaluación Auténtica y Micro-Defensas Orales (`6 horas`)

[![tests](https://github.com/alexmontejodeluna/fp-ia-evaluacion-oral-rubricas/actions/workflows/tests.yml/badge.svg)](https://github.com/alexmontejodeluna/fp-ia-evaluacion-oral-rubricas/actions/workflows/tests.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

## ¿Caben 174 minutos de turnos en 176 minutos disponibles?

**Alejandro Montejo de Luna** · **[Abrir la demo](https://alexmontejodeluna.github.io/fp-ia-evaluacion-oral-rubricas/)** · [Guía, caso de IA y solución](turnos/README.md) · [Descargar el planificador sin conexión](https://github.com/alexmontejodeluna/fp-ia-evaluacion-oral-rubricas/raw/refs/heads/main/docs/index.html)

Con 30 defensas y 6 ampliaciones simuladas, dejar todas las ampliaciones para el final obliga a reservar una quinta clase. Si dos ya están confirmadas tras las dos primeras clases, el ejemplo cabe en cuatro sin acortar ninguna intervención. Cambia el tiempo de inicio, comprueba los huecos y descarga los turnos en CSV. El planificador trabaja sin nombres ni notas.

## Kit docente de partida

Los resultados de la tabla son comprobaciones sobre casos construidos. En particular, ambos perfiles de respuesta oral son simulados. Las tasas de acierto del ejemplo no constituyen una validación con alumnado real.

Kit práctico de **6 horas (3 sesiones × 2 h)** para claustros de Formación Profesional y docencia técnica que aborda la alternativa constructiva a los detectores automáticos de IA: **enunciados resistentes a copia directa** y **micro-defensas orales estructuradas de 3 minutos** viables dentro de la carga real de profesorado.

![Resumen reproducible de evaluación auténtica y micro-defensas orales](assets/authentic_eval_overview.png)

> **Transparencia de datos:** el **100 %** de los enunciados (`24`), casos de defensa (`30`) y parámetros de carga horaria (`30 alumnos × 3 entregas`) es sintético y reproducible (`seed=20261215` vía `scripts/build_eval_fixtures.py`). Cero datos reales de alumnado.

---

## Resultados verificados (`results/metrics.json`)

| Módulo del kit | Baseline | Enfoque estructurado | Resultado reproducible |
| --- | --- | --- | --- |
| **1. Auditoría de enunciados (`24` tareas, `12` copiables)** | Conteo simple de palabras (`>= 40`) | Auditor de `5` requisitos (datos únicos, fallo real, *trade-off*, trazabilidad oral) | Recall sube de **16.67 %** (`2/12`, `0.2858` F1) a **100.0 %** (`12/12`, `0.0 %` FPR, **1.000 F1**) |
| **2. Micro-defensa oral `3 min` (`30` casos: `15` reales, `15` sin comprensión)** | Impresión sin guion (sesgo de fluidez verbal) | Rúbrica de `3` evidencias ancladas (`0–2` pts c/u, corte `>= 4`) | Acierto sube de **63.33 % -> 100.0 %** (`30/30`); falsa alarma en alumnado nervioso baja de **33.33 %** (`5/15`) **-> 0.0 %** (`0/15`); fuga en *bluffers* fluidos: **40.0 % -> 0.0 %** |
| **3. Carga horaria docente (`30 alumnos × 3 = 90` entregas)** | Oral individual largo (`15 min`/entrega) | **`3 min` universales + `8 min` extra en `20 %` límite** | **22.5 h -> 6.9 h/trimestre** (**−69.33 %** carga, `15.6 h` ahorradas con **100 %** cobertura del grupo) |

---

## Limitaciones honestas

1. **Simulación de sesgo verbal:** el módulo 2 modela de forma determinista el efecto conocido del sesgo de fluidez frente a preguntas técnicas concretas; en aula real conviene calibrar la rúbrica entre dos docentes al inicio del trimestre.
2. **Tiempos de aula:** las `6,9 h` contemplan defensa neta (`3'` + `8'` en `18/90` entregas); en horario real conviene reservar margen breve para cambios de equipo o arranque en laboratorio.

---

## Ejecución rápida y validación

```bash
python -m pip install -e ".[dev]"
python -m oral_eval_kit.cli verify-saved
python -m pytest -q
```

Guía del taller en [docs/guia_evaluacion_autentica_6h.md](docs/guia_evaluacion_autentica_6h.md) y tarjeta imprimible de 3 minutos en [docs/protocolo_microdefensa_3min.md](docs/protocolo_microdefensa_3min.md).

## Licencia

MIT © 2026 Alejandro Montejo de Luna ([`LICENSE`](LICENSE)).
