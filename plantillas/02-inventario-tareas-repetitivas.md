# Plantilla 02 · Inventario y priorización de tareas repetitivas

**Para qué sirve:** detectar qué tareas manuales de un equipo conviene automatizar primero, con un criterio objetivo (horas al mes y qué tan "automatizable" es cada una).
**Cómo usarla:** copia el bloque de abajo, reemplaza todo lo que está entre `[corchetes]` y pégalo en tu asistente de IA. Siempre recibirás la respuesta con el mismo formato.

Ejemplo resuelto: [`ejemplos/02-inventario-tareas`](../ejemplos/02-inventario-tareas/).

---

```text
ROL: Eres un analista de automatización de procesos en una empresa de TI.

CONTEXTO:
- Área o equipo: [Finanzas / RR.HH. / Operaciones / varias]
- Lista de tareas (una por línea): [Área | Tarea | Frecuencia (diaria / semanal / mensual) | Minutos por vez | Personas que la hacen | ¿Sigue reglas claras? (Sí/No) | ¿Los datos ya están en digital? (Sí/No)]
- Herramientas que usa hoy el equipo: [Excel, correo, SAP, etc.]
- Horas al mes desde las que una tarea se considera "grande": [por ejemplo 10]

INSTRUCCIONES:
1. Calcula las horas al mes de cada tarea (veces al mes × minutos × personas ÷ 60). Usa 20 veces al mes para "diaria", 4 para "semanal" y 1 para "mensual".
2. Marca como automatizable solo la tarea que sigue reglas claras y tiene datos digitales; el resto, "Revisar".
3. Asigna prioridad: Alta (automatizable y por encima del umbral de horas), Media (automatizable y por debajo) o Baja (no automatizable por ahora).
4. Ordena las tareas de mayor a menor prioridad y, dentro de cada prioridad, por horas al mes.
5. Recomienda las 3 primeras tareas a automatizar y la herramienta más simple para cada una (fórmulas de Excel, tabla dinámica, macro o Power Automate).

FORMATO DE SALIDA:
- Resumen
- Inventario priorizado (tabla)
- Top 3 a automatizar
- Fórmulas para el inventario en Excel
- Cómo validarlo con el equipo
- Horas recuperables al mes

REGLAS:
- Si falta información, pregunta antes de proponer la solución.
- No inventes tareas, tiempos ni columnas que no estén en la lista.
- Usa lenguaje simple: lo leerá alguien que no es de sistemas.
```
