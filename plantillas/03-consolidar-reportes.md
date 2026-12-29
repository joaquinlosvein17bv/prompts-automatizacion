# Plantilla 03 · Consolidar y validar reportes de varias fuentes

**Para qué sirve:** reemplazar el "copiar y pegar" de varios archivos (sedes, áreas, meses) en un solo resumen con validaciones automáticas y gráficos.
**Cómo usarla:** copia el bloque de abajo, reemplaza todo lo que está entre `[corchetes]` y pégalo en tu asistente de IA. Siempre recibirás la respuesta con el mismo formato.

Ejemplo resuelto: [`ejemplos/03-horas-extra-sedes`](../ejemplos/03-horas-extra-sedes/).

---

```text
ROL: Eres un analista de automatización de procesos en una empresa de TI.

CONTEXTO:
- Área: [Finanzas / RR.HH. / Operaciones]
- Reportes que se juntan hoy: [cuántos archivos, de dónde vienen y cada cuánto llegan]
- Columnas que tienen en común: [lista de columnas]
- Reglas de validación del negocio: [por ejemplo: "más de 40 horas extra al mes se revisa"]
- Qué resumen se entrega y a quién: [por ejemplo: total por sede y por mes al jefe de RR.HH.]
- Ejemplo de datos (sin información confidencial): [pega 3-5 filas]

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
