# 02-inventario-tareas-caso1-corrida2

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
- **6 tareas son automatizables** (65 h/mes). Las otras 4 (80 h/mes) quedan en "Revisar".
- Conviene empezar por la conciliación bancaria, el cruce de pedidos SAP con despachos y el reporte diario de despachos: **48,3 h/mes** en total.

**Dos supuestos por confirmar:**
1. La lista no tenía encabezados. Leí las columnas como: área, tarea, frecuencia, minutos por persona cada vez, personas, ¿reglas claras?, ¿datos digitales?
2. "Cruzar pedidos de SAP" da exactamente 10 h. La marqué **Alta** porque indicaste "desde 10". Si debe superar las 10 h, pasa a Media, pero sigue en el Top 3.

# Inventario priorizado

| # | Área | Tarea | Horas/mes | Reglas claras | Datos digitales | ¿Automatizable? | Prioridad |
|---|---|---|---:|---|---|---|---|
| 1 | Finanzas | Conciliar pagos del banco con facturas | 30,0 | Sí | Sí | Sí | Alta |
| 2 | Operaciones | Cruzar pedidos de SAP con despachos | 10,0 | Sí | Sí | Sí | Alta |
| 3 | Operaciones | Enviar reporte diario de despachos por correo | 8,3 | Sí | Sí | Sí | Media |
| 4 | RR.HH. | Registrar asistencia desde el marcador | 6,7 | Sí | Sí | Sí | Media |
| 5 | Finanzas | Preparar reporte de cuentas por cobrar | 6,0 | Sí | Sí | Sí | Media |
| 6 | RR.HH. | Consolidar horas extra de las sedes | 4,0 | Sí | Sí | Sí | Media |
| 7 | Operaciones | Responder consultas de estado de pedido | 40,0 | No | Sí | Revisar | Baja |
| 8 | Operaciones | Actualizar stock en Excel desde guías en papel | 20,0 | Sí | No | Revisar | Baja |
| 9 | RR.HH. | Evaluar candidatos después de la entrevista | 16,0 | No | Sí | Revisar | Baja |
| 10 | Finanzas | Revisar gastos de viaje con boletas en papel | 4,0 | No | No | Revisar | Baja |

"Baja" no significa poco importante. Responder consultas es la tarea que más horas consume: si se definen reglas claras, pasaría a Alta. Lo mismo ocurriría con el stock si las guías fueran digitales.

# Top 3 a automatizar

**1. Conciliar pagos del banco con facturas: fórmulas de Excel**
- Pegar los pagos en una hoja y las facturas en otra.
- Una fórmula busca cada pago por número de factura y compara el monto.
- La persona revisa solo lo que no coincide.
- *Por confirmar:* que el banco incluya el número de factura u otra referencia común.

**2. Cruzar pedidos de SAP con despachos: fórmulas de Excel**
- Exportar los pedidos de SAP a Excel y compararlos con los despachos por número de pedido.
- `SUMAR.SI` suma las entregas parciales y muestra lo pendiente.
- *Por confirmar:* que ambos listados usen el mismo número de pedido.

**3. Enviar reporte diario de despachos: Power Automate**
- Un flujo programado envía el archivo por Outlook a la misma hora.
- El archivo debe estar actualizado antes del envío y guardado en OneDrive o SharePoint.
- *Por confirmar:* que la empresa tenga acceso a Power Automate. Si no, se puede usar una macro de Excel con Outlook clásico.

# Fórmulas para el inventario en Excel

Coloca los datos desde la fila 2 y el umbral (**10**) en la celda **M1**.

| A | B | C | D | E | F | G | H | I | J | K |
|---|---|---|---|---|---|---|---|---|---|---|
| Área | Tarea | Frecuencia | Minutos | Personas | Reglas claras | Datos digitales | Veces/mes | Horas/mes | ¿Automatizable? | Prioridad |

Escribe estas fórmulas en la fila 2 y cópialas hacia abajo:

**H2, veces al mes**
```
=SI(C2="Diaria";20;SI(C2="Semanal";4;SI(C2="Mensual";1;"Revisar frecuencia")))
```

**I2, horas al mes**
```
=H2*D2*E2/60
```

**J2, ¿automatizable?**
```
=SI(Y(F2="Sí";G2="Sí");"Sí";"Revisar")
```

**K2, prioridad**
```
=SI(J2<>"Sí";"Baja";SI(I2>=$M$1;"Alta";"Media"))
```

**Total de horas automatizables**
```
=SUMAR.SI(J2:J11;"Sí";I2:I11)
```

- **Para ordenar:** Datos > Ordenar, primero por Prioridad con la lista personalizada *Alta, Media, Baja*, y luego por Horas/mes de mayor a menor.
- Escribe siempre "Sí" con tilde.
- Si Excel marca error, cambia `;` por `,`, según tu configuración regional.

# Cómo validarlo con el equipo

1. **Confirmar los datos:** pide a quien hace cada tarea que revise los minutos, la frecuencia y las personas. Aclara si los minutos son por persona o del equipo completo.
2. **Ver la tarea en vivo:** anota los pasos y los casos especiales.
3. **Probar con datos pasados:** compara el resultado automático con uno ya hecho a mano.
4. **Trabajar en paralelo:** mantén ambos métodos por un periodo acordado y registra las diferencias.
5. **Aprobar y asignar un responsable:** alguien del área da el visto bueno y atiende las fallas.

# Horas recuperables al mes

| Alcance | Máximo de horas/mes |
|---|---:|
| Conciliar pagos | 30,0 |
| Cruzar pedidos SAP | 10,0 |
| Reporte de despachos | 8,3 |
| **Total Top 3** | **48,3** |
| Las otras 3 automatizables | 16,7 |
| **Total de las 6 automatizables** | **65,0** |

Estas cifras son un **máximo, no un ahorro garantizado**, porque alguien seguirá preparando archivos y revisando excepciones. Mide ese tiempo en la prueba y réstalo:

**Horas recuperadas = horas actuales − horas que aún se dedican a la tarea**
