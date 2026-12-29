# 01-facturas-por-cobrar-caso1-corrida2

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

## Respuesta de Claude

## Resumen
Cada lunes se exportan las facturas de SAP, se calculan los días de atraso y se marcan las que pasan de 60 días.
Luego se suma lo pendiente y lo vencido por cliente, y se envía al jefe de cobranzas.

La información alcanza para proponer la solución. Hay tres puntos por confirmar al final.

## Pasos automatizables vs. manuales

| Paso | ¿Se automatiza? | Revisión humana |
|---|---|---|
| 1. Exportar de SAP | No, sigue manual | Verificar que el reporte esté completo |
| 2. Calcular días vencidos | Sí, con fórmula | No |
| 3. Pintar de rojo (más de 60 días) | Sí, con formato condicional | No |
| 4. Sumar por cliente | Sí, con fórmulas | Mirar los controles |
| 5. Enviar el correo | En parte: la tabla sale lista para pegar | Revisar los montos antes de enviar |

## Solución paso a paso
Bastan las fórmulas de Excel: no hace falta macro ni Power Automate.

**Una sola vez:**
1. Crea un Excel con dos hojas: `Facturas` y `Resumen`.
2. En `Facturas`, pega la exportación desde A1, con las columnas A a F en el orden de tu ejemplo.
3. En G1 escribe `Días vencidos`. Es una columna calculada, no viene de SAP.
4. En `Resumen`, escribe en la fila 3: `Cliente`, `Pendiente`, `Vencido`, `Vencido más de 60 días`.
5. Copia las fórmulas de la siguiente sección.

**Cada lunes:**
1. Exporta de SAP.
2. En `Facturas`, borra el contenido de A2:F2000 (no toques la columna G) y pega los datos nuevos.
3. Revisa que los dos controles de `Resumen` den 0.
4. Copia la tabla de `Resumen`, pégala en Outlook, revisa y envía.

## Fórmulas
Están en español. Si Excel marca error, cambia las comas por punto y coma (`;`).

**Resumen, B1:** pone la fecha de hoy.
```
=HOY()
```

**Facturas, G2 (arrastrar hasta G2000):** calcula los días de atraso solo de las pendientes; si aún no vence, pone 0.
```
=SI(F2="Pendiente",MAX(0,Resumen!$B$1-D2),"")
```
Da a la columna G formato **Número** sin decimales.

**Formato condicional:** pinta de rojo las pendientes con más de 60 días. Selecciona A2:G2000 y ve a Inicio > Formato condicional > Nueva regla > Utilice una fórmula.
```
=Y($F2="Pendiente",$G2>60)
```

**Resumen, A4 (no arrastrar):** lista los clientes con facturas pendientes, sin repetir.
```
=ORDENAR(UNICOS(FILTRAR(Facturas!B2:B2000,Facturas!F2:F2000="Pendiente")))
```
Requiere Excel 2021 o Microsoft 365. En versiones anteriores, copia los clientes a A4 y usa Datos > Quitar duplicados cada lunes.

**Resumen, B4 (arrastrar hasta la fila 200):** suma todo lo pendiente del cliente.
```
=SI(A4="","",SUMAR.SI.CONJUNTO(Facturas!E:E,Facturas!B:B,A4,Facturas!F:F,"Pendiente"))
```

**Resumen, C4 (arrastrar hasta la fila 200):** suma lo que tiene al menos 1 día de atraso.
```
=SI(A4="","",SUMAR.SI.CONJUNTO(Facturas!E:E,Facturas!B:B,A4,Facturas!F:F,"Pendiente",Facturas!G:G,">0"))
```

**Resumen, D4 (arrastrar hasta la fila 200):** suma lo que tiene más de 60 días de atraso.
```
=SI(A4="","",SUMAR.SI.CONJUNTO(Facturas!E:E,Facturas!B:B,A4,Facturas!F:F,"Pendiente",Facturas!G:G,">60"))
```

**Resumen, F1 (control 1):** debe dar 0; si no, falta un cliente en la lista.
```
=REDONDEAR(SUMAR.SI.CONJUNTO(Facturas!E:E,Facturas!F:F,"Pendiente")-SUMA(B4:B200),2)
```

**Resumen, F2 (control 2):** debe dar 0; si no, SAP exportó fechas o montos como texto y hay que convertirlos.
```
=SUMAPRODUCTO(--ESTEXTO(Facturas!D2:E2000))
```

## Cómo probarlo antes de entregarlo
1. Pega las 5 facturas del ejemplo y escribe `29/12/2026` en B1 de `Resumen`.
2. Compara los días: F001-0101 = **80** (rojo), F001-0103 = **58**, F001-0108 = **19**, F001-0109 = **9**. F001-0102 queda vacía por estar pagada.
3. Compara el resumen:

| Cliente | Pendiente | Vencido | Vencido más de 60 días |
|---|---|---|---|
| Comercial Andina SAC | 6,740.00 | 6,740.00 | 4,850.00 |
| Servicios Norte SAC | 6,400.00 | 6,400.00 | 0.00 |
| Tecnología Lima SA | 7,920.50 | 7,920.50 | 0.00 |
| **Total (para comparar)** | **21,060.50** | **21,060.50** | **4,850.00** |

4. Prueba el límite: con `31/12/2026`, F001-0103 tiene 60 días y no se pinta. Con `01/01/2027` tiene 61 y sí se pinta.
5. **Vuelve a poner `=HOY()` en B1.**
6. El primer lunes, hazlo también a mano y compara ambos resultados.

## Tiempo ahorrado estimado

| | Por semana | Por mes (4.33 semanas) |
|---|---|---|
| Hoy | 90 min | 6.5 h |
| Con la plantilla | 15 min (supuesto) | 1.1 h |
| **Ahorro** | **75 min** | **5.4 h aprox.** |

Los 15 minutos cubren exportar, pegar, revisar y enviar. Mídelos las primeras semanas para ajustar el cálculo.

## Por confirmar
1. **¿"Vencido" es desde el día 1 o solo pasados los 60 días?** Incluí ambas columnas; borra la que no uses.
2. **¿Existen otros estados, como "Pago parcial" o "Anulada"?** Hoy solo se suma lo que dice exactamente "Pendiente".
3. **¿Todas las facturas están en soles?** Si hay dólares, no deben sumarse juntas.
