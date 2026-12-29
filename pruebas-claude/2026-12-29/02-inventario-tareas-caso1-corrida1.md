# 02-inventario-tareas-caso1-corrida1

- Modelo: `claude-opus-5-6`
- Fecha: 2026-12-29
- Comando: `claude -p --system-prompt You are Claude, an AI assistant made by Anthropic. ...` (sin herramientas, sin MCP, sin ajustes de usuario)

## Prompt enviado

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

## Respuesta de Claude

# Resumen

- Las 10 tareas suman **145 horas al mes**.
- **6 son automatizables** (65 horas) y **4 quedan en "Revisar"** (80 horas).
- Las 3 primeras a automatizar son la conciliación de pagos, el cruce de pedidos de SAP con despachos y el reporte diario de despachos. Hoy suman **48,3 horas al mes**.

**Dos supuestos por confirmar**
1. **Columnas:** la lista no traía títulos. Las leí como Área, Tarea, Frecuencia, Minutos, Personas, Reglas claras y Datos digitales. Tomé los minutos como tiempo **por persona**.
2. **Umbral:** "Cruzar pedidos de SAP con despachos" suma exactamente 10 horas. La marqué Alta porque pediste considerar grande una tarea "desde" 10 horas. Si debe superar las 10, pasa a Media, pero sigue en el top 3.

# Inventario priorizado

| # | Área | Tarea | Frecuencia | Horas al mes | Automatizable | Prioridad |
|---|---|---|---|---:|---|---|
| 1 | Finanzas | Conciliar pagos del banco con facturas | Diaria | 30,0 | Sí | Alta |
| 2 | Operaciones | Cruzar pedidos de SAP con despachos | Semanal | 10,0 | Sí | Alta |
| 3 | Operaciones | Enviar reporte diario de despachos por correo | Diaria | 8,3 | Sí | Media |
| 4 | RR.HH. | Registrar asistencia desde el marcador | Diaria | 6,7 | Sí | Media |
| 5 | Finanzas | Preparar reporte de cuentas por cobrar | Semanal | 6,0 | Sí | Media |
| 6 | RR.HH. | Consolidar horas extra de las sedes | Mensual | 4,0 | Sí | Media |
| 7 | Operaciones | Responder consultas de estado de pedido | Diaria | 40,0 | Revisar (sin reglas claras) | Baja |
| 8 | Operaciones | Actualizar stock en Excel desde guías en papel | Diaria | 20,0 | Revisar (datos en papel) | Baja |
| 9 | RR.HH. | Evaluar candidatos después de la entrevista | Semanal | 16,0 | Revisar (requiere criterio humano) | Baja |
| 10 | Finanzas | Revisar gastos de viaje con boletas en papel | Semanal | 4,0 | Revisar (papel y sin reglas claras) | Baja |

**Baja no significa poco importante.** Responder consultas es la tarea que más tiempo consume (40 horas). Convendría definir reglas o respuestas estándar y volver a evaluarla. La de stock podría automatizarse si las guías fueran digitales.

# Top 3 a automatizar

**1. Conciliar pagos del banco con facturas: fórmulas de Excel**
- Se pegan los pagos y las facturas en dos hojas. Una fórmula como `BUSCARX` busca cada factura y compara los montos.
- La persona revisa solo lo que no coincide.
- **Requisito:** un dato común, como el número de factura.

**2. Cruzar pedidos de SAP con despachos: fórmulas de Excel**
- Se exportan los pedidos de SAP a Excel y se comparan con los despachos por número de pedido.
- El resultado muestra los pedidos sin despacho o con diferencias.
- **Requisito:** que ambos listados usen el mismo número de pedido.

**3. Enviar reporte diario de despachos por correo: Power Automate**
- Un flujo programado envía el archivo por Outlook a la hora definida.
- **Requisitos:** tener licencia, guardar el archivo en OneDrive o SharePoint y mantener los datos actualizados.
- **Alternativa:** si no hay Power Automate, una macro de Excel que prepare y envíe el correo con un botón.

# Fórmulas para el inventario en Excel

Coloca los títulos en la fila 1 y los datos desde la fila 2:

| A | B | C | D | E | F | G | H | I | J |
|---|---|---|---|---|---|---|---|---|---|
| Área | Tarea | Frecuencia | Minutos | Personas | Reglas claras | Datos digitales | Horas al mes | Automatizable | Prioridad |

Escribe el umbral, `10`, en la celda **M1**. Luego copia estas fórmulas hacia abajo:

**H2, horas al mes**
```
=SI(C2="Diaria";20;SI(C2="Semanal";4;SI(C2="Mensual";1;0)))*D2*E2/60
```

**I2, automatizable**
```
=SI(Y(F2="Sí";G2="Sí");"Sí";"Revisar")
```

**J2, prioridad**
```
=SI(I2="Sí";SI(H2>=$M$1;"Alta";"Media");"Baja")
```

- Si Excel marca error, cambia los `;` por `,`. Depende de la configuración regional.
- Escribe "Sí" siempre con tilde.
- **Para ordenar:** en Datos > Ordenar, elige Prioridad con la lista personalizada `Alta, Media, Baja`. Agrega un segundo nivel por Horas al mes, de mayor a menor. El orden alfabético normal pondría Baja antes que Media.

# Cómo validarlo con el equipo

1. **Confirmar los datos:** quien hace cada tarea revisa los minutos, las personas y la frecuencia.
2. **Revisar las reglas:** pedir que expliquen los pasos y las excepciones, como pagos parciales o facturas duplicadas.
3. **Probar con datos pasados:** usar un periodo ya cerrado y comparar con el resultado manual.
4. **Trabajar en paralelo:** mantener ambos métodos por un periodo corto, por ejemplo, dos semanas.
5. **Medir y aprobar:** registrar el tiempo nuevo y los errores. El responsable del área decide si se adopta.

# Horas recuperables al mes

| Tarea | Máximo recuperable |
|---|---:|
| Conciliar pagos | 30,0 |
| Cruzar pedidos de SAP | 10,0 |
| Enviar reporte de despachos | 8,3 |
| **Total del top 3** | **48,3** |
| Otras 3 automatizables | 16,7 |
| **Total de las 6 automatizables** | **65,0** |

Estas cifras son un **techo, no una promesa**, porque seguirá haciendo falta revisar diferencias y excepciones. Por ejemplo, si se ahorrara la mitad del tiempo del top 3, se recuperarían unas **24 horas al mes**. El ahorro real se conocerá con la prueba en paralelo.
