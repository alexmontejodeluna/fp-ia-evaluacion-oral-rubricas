# ¿Por qué 174 minutos de turnos pueden no caber en 176?

**Alejandro Montejo de Luna** · Planificación docente de una entrega de IA · [Licencia MIT](../LICENSE)

**[Abrir la demo](https://alexmontejodeluna.github.io/fp-ia-evaluacion-oral-rubricas/)** · [Descargar HTML para usar sin conexión](https://github.com/alexmontejodeluna/fp-ia-evaluacion-oral-rubricas/raw/refs/heads/main/docs/index.html) · [Ejemplo reproducible](ejemplo.json) · [Rúbrica de la defensa](../docs/protocolo_microdefensa_3min.md)

## Para la reunión docente

Usa el ejemplo con un solo docente. Prueba primero con cero ampliaciones confirmadas. Después cambia el selector a una y luego a dos. Abre «Ver los turnos», imprime la hoja o descarga el CSV. Los códigos D y A son reservas de tiempo independientes. No hay nombres, datos personales ni calificaciones automáticas.

Se toma **una** de las entregas del [modelo sintético del trimestre](../data/faculty_workload.json). Las 30 defensas duran 3 minutos cada una y se reservan 6 ampliaciones de 8 minutos. La proporción de ampliaciones es un supuesto del ejercicio. Se añaden 6 minutos para abrir cada clase de 50 y un minuto de registro después de cada intervención, incluida la última. Las dos primeras clases se dedican al primer turno de cada participante.

- Tiempo oral neto de una entrega = 30 × 3 + 6 × 8 = 138 minutos. Las tres entregas del modelo de partida suman 414 minutos netos, o 6,9 horas.
- El registro añade 36 minutos por entrega. Hay que colocar 174 minutos en bloques completos de 4 y 9. Cuatro clases dejan 4 × 44 = 176 minutos útiles.
- Cada ampliación adelantada debe corresponder a una defensa ya realizada en las dos primeras clases y estar confirmada antes de la tercera. En la última tanda se hacen las primeras defensas pendientes antes de las ampliaciones restantes.

| Clase | Primero todas las defensas | Min libres | Dos ampliaciones confirmadas | Min libres |
|---|---|---:|---|---:|
| 1 | 11 defensas | 0 | 11 defensas | 0 |
| 2 | 11 defensas | 0 | 11 defensas | 0 |
| 3 | 8 defensas y 1 ampliación | 3 | 6 defensas y 2 ampliaciones | 2 |
| 4 | 4 ampliaciones | 8 | 2 defensas y 4 ampliaciones | 0 |
| 5 | 1 ampliación | 35 | No hace falta | — |

**Punto de decisión.** Si todas las defensas van primero, sobran 3 y 8 minutos en clases distintas. Ningún hueco admite los 9 minutos seguidos de la ampliación que falta. Adelantar una sola tampoco resuelve el problema. Con dos confirmadas se dedican 42 minutos útiles a la tercera clase y 44 a la cuarta. No se recorta la intervención de nadie.

**Plan de contingencia.** Si tras la segunda clase no hay dos casos confirmados o existen necesidades de tiempo adicional, mantén la reserva de la quinta sesión y revisa el horario. No selecciones a nadie para completar un cupo. Las ampliaciones buscan aclarar una evidencia pendiente. El ejemplo no estima ahorro de trabajo, tasas reales de dudas, aprendizaje ni validez de una calificación. Tampoco contempla la disponibilidad individual, pausas, adaptaciones, cambios de aula o incidencias. Compruébalos antes de asignar reservas.

## Práctica de IA · ¿Qué aviso se queda fuera?

**Objetivo.** Justificar una decisión de clasificación, predecir el efecto de cambiar un umbral e identificar un error concreto. Entrega la siguiente tabla sin las soluciones. Son seis avisos inventados con puntuaciones de un clasificador simulado. No son probabilidades calibradas.

| Aviso | A | B | C | D | E | F |
|---|---:|---:|---:|---:|---:|---:|
| Puntuación | 92 | 83 | 74 | 65 | 39 | 24 |
| Urgente | Sí | No | Sí | Sí | No | Sí |

La cola prioritaria incluye puntuaciones mayores o iguales al umbral. Una respuesta simulada de un asistente dice «Bajar de 80 a 60 siempre añade falsas alarmas». Se puede discutir en papel o pedir a Claude una segunda opinión con la tabla ficticia. La defensa se hace con la tabla y los cálculos propios.

| Minuto | Pregunta | Evidencia para la máxima puntuación |
|---|---|---|
| 1 | Si solo pudieras revisar dos avisos, ¿qué umbral de los dos elegirías? | 80 selecciona A y B. Con 60 habría cuatro avisos y se excedería la capacidad. |
| 2 | Predice el cambio de falsas alarmas. Después compruébalo. | Entran C y D, ambos urgentes. B sigue siendo la única falsa alarma. Los aciertos urgentes pasan de uno a tres. |
| 3 | ¿Qué caso sigue sin atenderse? | F es urgente y puntúa 24. Queda fuera con ambos umbrales. Proponer revisar una muestra de los descartados. |

Aplicar la [rúbrica común](../docs/protocolo_microdefensa_3min.md). Cada criterio vale 0 por respuesta ausente o incompatible con los datos, 1 por explicación parcial y 2 por justificación completa. El umbral didáctico del kit es 4 sobre 6. Anotar la evidencia, sin dar puntos por soltura verbal.

**Ejemplo de ampliación de ocho minutos.** Dedicar dos minutos a reconstruir la cola de 60, tres a cambiar solo la etiqueta de C a «No» y tres a contrastar el resultado con la afirmación del asistente. Ahora hay dos falsas alarmas en 60 y una en 80. Pedir que se explique por qué la palabra «siempre» era injustificada. El segundo evaluador puede usar la misma pauta para revisar desacuerdos.

## Cómo se comprueba

Con Python 3.11 o posterior desde la raíz y Node.js para la comprobación adicional de la interfaz.

```sh
python -m unittest discover -s tests -p test_turnos.py -v
node turnos/comprobar.cjs
```

[El planificador](planificar.py) llena las dos primeras clases con defensas y busca por programación dinámica la secuencia más corta entre los turnos restantes. Ante empate prefiere colocar más defensas en la primera clase que difiera y después más ampliaciones. El óptimo se refiere solo a las reglas de este ejercicio.

[La prueba independiente](../tests/test_turnos.py) enumera los repartos de las seis ampliaciones en una clase menos e intenta llenar el resto con defensas. Para un reparto de ampliaciones fijo, colocar cada defensa cuanto antes no retrasa la autorización de ninguna ampliación. Comprueba 26 capacidades útiles × 3 tiempos de registro × 7 valores de disponibilidad = 546 casos. El [control de la interfaz](comprobar.cjs) recorre las 16 duraciones de clase, 11 tiempos de inicio, 3 de registro y 7 valores de disponibilidad. Verifica los 36 turnos de cada una de las 3.696 configuraciones, la ausencia de solapamientos y los límites de clase. Varias configuraciones tienen la misma capacidad útil.

Para regenerar el HTML independiente y el resumen, ejecutar `python turnos/planificar.py`. Los controles modifican los supuestos de horario. El tamaño del grupo, la duración de las intervenciones y las seis reservas son fijos en esta actividad.

![Horario sintético. Se necesitan cinco clases con todas las defensas al principio. Adelantar dos ampliaciones ya confirmadas a la tercera clase permite terminar en cuatro.](agenda.png)

[Gráfico reproducible](grafico.ps1) · En PowerShell 7 para Windows, ejecuta `./turnos/grafico.ps1` después de comprobar el ejemplo. Cada franja representa el tiempo útil de una sola clase.
