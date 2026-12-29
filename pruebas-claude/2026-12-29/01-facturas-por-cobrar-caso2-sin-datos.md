# 01-facturas-por-cobrar-caso2-sin-datos

- Modelo: `claude-opus-5-6`
- Fecha: 2026-12-29
- Comando: `claude -p --system-prompt You are Claude, an AI assistant made by Anthropic. ...` (sin herramientas, sin MCP, sin ajustes de usuario)

## Prompt enviado

```text
ROL: Eres un analista de automatización de procesos en una empresa de TI.

CONTEXTO:
- Área: Finanzas
- Tarea manual actual: 1) Cada lunes exporto de SAP las facturas emitidas a un Excel. 2) En cada factura pendiente resto a mano la fecha de hoy menos la fecha de vencimiento para saber cuántos días está vencida. 3) Pinto de rojo las que pasan los 60 días. 4) Sumo con la calculadora lo pendiente y lo vencido de cada cliente. 5) Copio esos totales en un correo al jefe de cobranzas. Me toma unos 90 minutos cada lunes.
- Frecuencia: semanal
- Herramientas que usa hoy: SAP (exportación a Excel), Excel, Outlook
- Ejemplo de datos (sin información confidencial):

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

## Respuesta de Claude

Falta el ejemplo de datos: el campo "Ejemplo de datos" llegó vacío. Como pediste no inventar columnas y preguntar antes de proponer, necesito algunos datos para darte las fórmulas. Mientras tanto, esto ya se puede adelantar.

## Resumen
Cada lunes exportas de SAP las facturas emitidas, calculas los días de vencimiento de las pendientes y marcas en rojo las que pasan de 60.
Luego sumas lo pendiente y lo vencido por cliente y envías los totales por correo al jefe de cobranzas (unos 90 minutos).

## Pasos automatizables vs. manuales (preliminar)

| Paso | ¿Automatizable? | Revisión humana |
|---|---|---|
| 1. Exportar de SAP | Por ahora, manual | Confirmar que el archivo esté completo y actualizado |
| 2. Calcular días vencidos | Sí | Revisar fechas vacías o raras |
| 3. Pintar de rojo las de más de 60 días | Sí | No hace falta |
| 4. Sumar por cliente | Sí | Comparar el total general con SAP |
| 5. Preparar el correo | En parte | Revisar los totales antes de enviar |

## Lo que necesito de ti

**Imprescindible**
1. **Ejemplo de datos:** pega los encabezados exactos y de 3 a 5 filas ficticias, con al menos una factura pagada, una pendiente sin vencer y una con más de 60 días vencida. Indica también en qué fila y columna empieza la tabla.
2. **Factura pendiente:** ¿cómo la reconoces? Por ejemplo, por una columna de estado, un saldo o una fecha de pago vacía.
3. **"Vencido" en el correo:** ¿es todo lo que ya pasó su fecha de vencimiento o solo lo que supera los 60 días?
4. **Casos especiales:** ¿hay pagos parciales, notas de crédito o más de una moneda?

**Para que las fórmulas funcionen al copiarlas**

5. **Excel:** ¿qué versión usas, en qué idioma está y separa las fórmulas con `;` o con `,`?
6. **Correo:** ¿los totales van como tabla en el mensaje o como archivo adjunto?

Con las respuestas te entrego la solución paso a paso, las fórmulas explicadas, la prueba previa y el tiempo ahorrado por mes. Para ese último cálculo, dime también, si lo sabes, **cuántos de los 90 minutos se van en cada paso**.

Por lo que describes, probablemente baste con fórmulas, formato condicional y quizá una tabla dinámica, sin macros ni Power Automate. Lo confirmo cuando vea los datos.
