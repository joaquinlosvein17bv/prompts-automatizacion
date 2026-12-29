# Ejemplo 02 · Inventario de tareas repetitivas (varias áreas)

Plantilla usada: [`plantillas/02-inventario-tareas-repetitivas.md`](../../plantillas/02-inventario-tareas-repetitivas.md).
Solo cambian los datos entre corchetes; el resto del prompt queda igual. Los datos son ficticios.

- Respuesta esperada: [`respuesta.md`](respuesta.md)
- Solución lista para usar: [`inventario-tareas.xlsx`](inventario-tareas.xlsx)

```text
ROL: Eres un analista de automatización de procesos en una empresa de TI.

CONTEXTO:
- Área o equipo: Finanzas, RR.HH. y Operaciones
- Lista de tareas (una por línea):
  Finanzas | Conciliar pagos del banco con facturas | Diaria | 45 | 2 | Sí | Sí
  Finanzas | Preparar reporte de cuentas por cobrar | Semanal | 90 | 1 | Sí | Sí
  Finanzas | Revisar gastos de viaje con boletas en papel | Semanal | 60 | 1 | No | No
  RR.HH. | Consolidar horas extra de las sedes | Mensual | 240 | 1 | Sí | Sí
  RR.HH. | Registrar asistencia desde el marcador | Diaria | 20 | 1 | Sí | Sí
  RR.HH. | Evaluar candidatos después de la entrevista | Semanal | 120 | 2 | No | Sí
  Operaciones | Actualizar stock en Excel desde guías en papel | Diaria | 30 | 2 | Sí | No
  Operaciones | Enviar reporte diario de despachos por correo | Diaria | 25 | 1 | Sí | Sí
  Operaciones | Cruzar pedidos de SAP con despachos | Semanal | 150 | 1 | Sí | Sí
  Operaciones | Responder consultas de estado de pedido | Diaria | 40 | 3 | No | Sí
- Herramientas que usa hoy el equipo: Excel, Outlook, SAP
- Horas al mes desde las que una tarea se considera "grande": 10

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
