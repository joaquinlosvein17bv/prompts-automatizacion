# Ejemplo 01 · Facturas por cobrar (Finanzas)

Plantilla usada: [`plantillas/01-automatizar-tarea-excel.md`](../../plantillas/01-automatizar-tarea-excel.md).
Solo cambian los datos entre corchetes; el resto del prompt queda igual. Los datos son ficticios.

- Respuesta esperada: [`respuesta.md`](respuesta.md)
- Solución lista para usar: [`facturas-por-cobrar.xlsx`](facturas-por-cobrar.xlsx)

```text
ROL: Eres un analista de automatización de procesos en una empresa de TI.

CONTEXTO:
- Área: Finanzas
- Tarea manual actual: 1) Cada lunes exporto de SAP las facturas emitidas a un Excel. 2) En cada factura pendiente resto a mano la fecha de hoy menos la fecha de vencimiento para saber cuántos días está vencida. 3) Pinto de rojo las que pasan los 60 días. 4) Sumo con la calculadora lo pendiente y lo vencido de cada cliente. 5) Copio esos totales en un correo al jefe de cobranzas. Me toma unos 90 minutos cada lunes.
- Frecuencia: semanal
- Herramientas que usa hoy: SAP (exportación a Excel), Excel, Outlook
- Ejemplo de datos (sin información confidencial):
  N° factura | Cliente | Fecha emisión | Fecha vencimiento | Monto (S/) | Estado
  F001-0101 | Comercial Andina SAC | 10/09/2026 | 10/10/2026 | 4,850.00 | Pendiente
  F001-0102 | Distribuidora Sur EIRL | 18/09/2026 | 18/10/2026 | 2,300.00 | Pagada
  F001-0103 | Tecnología Lima SA | 02/10/2026 | 01/11/2026 | 7,920.50 | Pendiente
  F001-0108 | Servicios Norte SAC | 10/11/2026 | 10/12/2026 | 6,400.00 | Pendiente
  F001-0109 | Comercial Andina SAC | 20/11/2026 | 20/12/2026 | 1,890.00 | Pendiente

INSTRUCCIONES:
1. Resume la tarea en 2 líneas.
2. Indica qué pasos se pueden automatizar y cuáles necesitan revisión humana.
3. Propón la solución más simple posible (fórmulas de Excel, tabla dinámica, macro o Power Automate), en ese orden de preferencia.
4. Da las fórmulas o el código listos para copiar, explicando cada uno en una línea.
5. Estima el tiempo ahorrado por mes.

FORMATO DE SALIDA:
- Resumen
- Pasos automatizables vs. manuales (tabla)
- Solución paso a paso
- Fórmulas / código
- Cómo probarlo antes de entregarlo
- Tiempo ahorrado estimado

REGLAS:
- Si falta información, pregunta antes de proponer la solución.
- No inventes datos ni columnas que no estén en el ejemplo.
- Usa lenguaje simple: lo leerá alguien que no es de sistemas.
```
