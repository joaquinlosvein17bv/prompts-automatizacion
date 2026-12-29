# 01-facturas-por-cobrar-caso1-corrida1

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
Cada lunes se exportan de SAP las facturas emitidas, se calculan los días vencidos y se marcan en rojo las que pasan de 60.
Luego se suma lo pendiente y lo vencido por cliente y se envía por correo al jefe de cobranzas.

**No falta información que impida proponer la solución.** Asumo que:
- "Vencido" es toda factura pendiente con 1 día o más de atraso.
- El monto exportado es el saldo por cobrar. Si hay pagos parciales, avísame, porque el cálculo cambiaría.

## Pasos automatizables vs. manuales

| Paso | ¿Automatizable? | Qué queda para la persona |
|---|---|---|
| 1. Exportar de SAP | No en esta versión | Exportar y pegar los datos |
| 2. Calcular días vencidos | Sí, con fórmula | Nada |
| 3. Pintar de rojo | Sí, con formato condicional | Nada |
| 4. Sumar por cliente | Sí, con fórmula | Revisar que el control dé 0 |
| 5. Enviar correo | En parte | Pegar el cuadro, revisar y enviar |

## Solución paso a paso
Bastan las fórmulas de Excel, sin tabla dinámica, macro ni Power Automate.

**Preparación (una sola vez)**
1. Crea un libro con dos hojas: `Datos` y `Resumen`.
2. En `Datos`, pega la exportación desde A1, con las columnas en el orden de tu ejemplo (A a F).
3. En G1 escribe `Días vencidos`. Es la única columna nueva y contiene el cálculo que hoy haces a mano.
4. En `Resumen`, escribe `Fecha de corte` en A1 y `Control` en A2.
5. En la fila 3 de `Resumen`, escribe estos títulos: `Cliente`, `Pendiente`, `Vencido`, `Vencido más de 60 días`.
6. Copia las fórmulas de la siguiente sección.

**Cada lunes**
1. Exporta de SAP.
2. Borra el contenido de A a F en `Datos`, desde la fila 2, **sin tocar la columna G**. Pega los datos nuevos.
3. Revisa que el control dé 0.
4. Copia el cuadro de `Resumen` en el correo, revisa y envía.

## Fórmulas / código
Están en español y con punto y coma. Si Excel marca error, prueba con comas.

**`Datos`, G2 (copiar hasta la fila 2000):** calcula los días de atraso solo de las pendientes.
```excel
=SI(F2="Pendiente";MAX(0;Resumen!$B$1-D2);"")
```

**Formato condicional en `Datos`:** pinta de rojo las pendientes con más de 60 días. Selecciona A2:G2000 y ve a Inicio > Formato condicional > Nueva regla > Utilice una fórmula.
```excel
=Y($F2="Pendiente";$G2>60)
```

**`Resumen`, B1:** pone la fecha de hoy.
```excel
=HOY()
```

**`Resumen`, B2:** compara el total pendiente con la suma por cliente; debe dar 0.
```excel
=REDONDEAR(SUMAR.SI.CONJUNTO(Datos!E:E;Datos!F:F;"Pendiente")-SUMA(B4:B200);2)
```

**`Resumen`, A4 (no copiar hacia abajo):** lista sola los clientes con facturas pendientes.
```excel
=ORDENAR(UNICOS(FILTRAR(Datos!B2:B2000;Datos!F2:F2000="Pendiente")))
```
Requiere Excel 2021 o Microsoft 365. En versiones anteriores, copia los clientes en A4 y usa Datos > Quitar duplicados cada lunes.

**`Resumen`, B4 (copiar hasta la fila 200):** suma lo pendiente del cliente.
```excel
=SI(A4="";"";SUMAR.SI.CONJUNTO(Datos!E:E;Datos!B:B;A4;Datos!F:F;"Pendiente"))
```

**`Resumen`, C4 (copiar hasta la fila 200):** suma lo vencido del cliente.
```excel
=SI(A4="";"";SUMAR.SI.CONJUNTO(Datos!E:E;Datos!B:B;A4;Datos!F:F;"Pendiente";Datos!G:G;">0"))
```

**`Resumen`, D4 (copiar hasta la fila 200):** suma lo vencido por más de 60 días.
```excel
=SI(A4="";"";SUMAR.SI.CONJUNTO(Datos!E:E;Datos!B:B;A4;Datos!F:F;"Pendiente";Datos!G:G;">60"))
```

**Texto del correo:**
```text
Asunto: Facturas pendientes y vencidas por cliente

Hola:
Te comparto el resumen de facturas pendientes y vencidas a la fecha de hoy.
[Pegar aquí el cuadro]
Saludos.
```

## Cómo probarlo antes de entregarlo
1. **Carga las 5 facturas del ejemplo** y escribe `15/12/2026` en B1 de `Resumen`. Debe salir:

| Cliente | Pendiente | Vencido | Más de 60 días |
|---|---:|---:|---:|
| Comercial Andina SAC | 6,740.00 | 4,850.00 | 4,850.00 |
| Servicios Norte SAC | 6,400.00 | 6,400.00 | 0.00 |
| Tecnología Lima SA | 7,920.50 | 7,920.50 | 0.00 |

2. **Revisa el detalle:** solo F001-0101 debe estar en rojo, con 66 días. Distribuidora Sur no debe aparecer porque su factura está pagada.
3. **Comprueba que SAP exporte fechas y montos reales, no texto:** en una celda libre, `=ESNUMERO(Datos!D2)` y `=ESNUMERO(Datos!E2)` deben dar VERDADERO. Si no, usa Datos > Texto en columnas; para las fechas, elige el formato DMA.
4. **Vuelve a poner `=HOY()` en B1.**
5. **Haz el proceso manual y el nuevo en paralelo un lunes** y compara los totales.

Si algún lunes hay más de 1,999 facturas o 197 clientes, amplía los rangos.

## Tiempo ahorrado estimado

| | Por semana | Por mes (4 lunes) |
|---|---:|---:|
| Hoy | 90 min | 6 h |
| Con la solución | 15 min | 1 h |
| **Ahorro** | **75 min** | **5 h** |

Los 15 minutos son un supuesto para exportar, pegar, revisar y enviar. Mídelo en los primeros lunes para confirmar el ahorro.
