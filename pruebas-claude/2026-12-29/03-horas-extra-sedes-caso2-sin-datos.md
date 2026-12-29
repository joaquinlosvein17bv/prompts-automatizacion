# 03-horas-extra-sedes-caso2-sin-datos

- Modelo: `claude-opus-5-6`
- Fecha: 2026-12-29
- Comando: `claude -p --system-prompt You are Claude, an AI assistant made by Anthropic. ...` (sin herramientas, sin MCP, sin ajustes de usuario)

## Prompt enviado

```text
ROL: Eres un analista de automatización de procesos en una empresa de TI.

CONTEXTO:
- Área: RR.HH.
- Reportes que se juntan hoy: 3 archivos de Excel, uno por sede (Lima, Arequipa y Trujillo). Llegan por correo el primer día hábil de cada mes. Hoy los abro uno por uno, copio y pego sus filas en un archivo general, busco errores a ojo y armo el resumen a mano. Me toma unas 4 horas al mes.
- Columnas que tienen en común: Sede, Mes, Código empleado, Área, Horas extra, Tarifa por hora (S/)
- Reglas de validación del negocio: más de 40 horas extra al mes por persona se revisa; no puede haber dos filas de la misma persona en la misma sede y el mismo mes.
- Qué resumen se entrega y a quién: total de horas extra por sede y por mes, y el monto a pagar por sede, al jefe de RR.HH.
- Ejemplo de datos (sin información confidencial):

INSTRUCCIONES:
1. Resume el proceso actual en 2 líneas.
2. Propón cómo juntar los reportes en una sola tabla sin copiar y pegar (Power Query primero; fórmulas solo si Power Query no está disponible).
3. Convierte cada regla de validación en una columna que marque "OK" o "Revisar".
4. Arma el resumen pedido con fórmulas y propone un gráfico para leerlo de un vistazo.
5. Estima el tiempo ahorrado por mes.

FORMATO DE SALIDA:
- Resumen
- Cómo se juntan los reportes
- Validaciones (tabla regla → columna)
- Fórmulas del resumen
- Gráfico recomendado
- Cómo probarlo antes de entregarlo
- Tiempo ahorrado estimado

REGLAS:
- Si falta información, pregunta antes de proponer la solución.
- No inventes datos ni columnas que no estén en el ejemplo.
- Usa lenguaje simple: lo leerá alguien que no es de sistemas.
```

## Respuesta de Claude

Antes de proponer la solución necesito algunos datos, porque el ejemplo de datos llegó vacío y hay puntos que cambian las fórmulas.

**Imprescindibles**

1. **Ejemplo de datos:** ¿puedes pegar los encabezados y de 5 a 10 filas ficticias, con al menos una fila de cada sede? Me sirve sobre todo para ver cómo viene escrito el mes (por ejemplo, "Enero", "01/2026" o una fecha).
2. **Monto a pagar:** ¿es simplemente Horas extra × Tarifa por hora? ¿O la tarifa es la hora normal y falta sumar el recargo por horas extra? Si hay recargo, indícame los porcentajes que aplica tu empresa.
3. **Versión de Excel:** ¿cuál usas (365, 2021, 2016, Mac, web)? ¿Ves la opción **Datos > Obtener datos > Desde un archivo > Desde una carpeta**? Con eso sabré si puedes usar Power Query.
4. **Formato de los archivos:** ¿los tres tienen los mismos encabezados, escritos igual, y una sola hoja con datos? ¿Hay títulos, filas vacías o totales que no sean datos?

**Reglas por confirmar** (si no me dices lo contrario, usaré lo propuesto)

| Duda | Propuesta |
|---|---|
| Si una persona aparece en dos sedes el mismo mes, ¿el límite de 40 horas es por sede o sumando todo? | Sumando todas sus horas del mes |
| ¿Las filas marcadas "Revisar" entran en los totales? | Sí, pero muestro aparte cuántas horas y qué monto están por revisar |
| ¿El monto por sede va por mes o acumulado? | Por mes, con un total acumulado |
| ¿Cada archivo trae solo un mes o también los anteriores? | Solo un mes, y se guardan todos para tener el historial |

**Para calcular mejor el ahorro**

5. ¿Cómo se reparten, más o menos, tus 4 horas entre juntar archivos, buscar errores y armar el resumen? ¿Cuántas filas trae cada archivo?

Puedes responder con el número de cada pregunta y poner "ok" a la tabla si estás de acuerdo. Con eso te entrego la solución completa en el formato que pediste, con los pasos y las fórmulas listos para copiar.
