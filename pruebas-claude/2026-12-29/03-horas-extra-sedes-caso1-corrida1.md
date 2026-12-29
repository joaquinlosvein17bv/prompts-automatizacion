# 03-horas-extra-sedes-caso1-corrida1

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
  Sede | Mes | Código empleado | Área | Horas extra | Tarifa por hora (S/)
  Lima | 2026-10 | E-101 | Ventas | 12 | 18.00
  Lima | 2026-12 | E-102 | Soporte | 45 | 20.00
  Arequipa | 2026-11 | E-201 | Operaciones | 9 | 16.00
  Arequipa | 2026-11 | E-201 | Operaciones | 9 | 16.00
  Trujillo | 2026-10 | E-301 | Soporte | 15 | 20.00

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

Antes de proponer la solución necesito confirmar 6 puntos, porque cambian los montos o la forma de armar el archivo. Si mi sugerencia te sirve, responde **"ok a todo"** o indica solo los números que cambian.

**Afectan el monto a pagar**

1. **Filas duplicadas:** ¿se paga una sola o ninguna hasta revisarlas? En tu ejemplo, E-201 (Arequipa) aparece dos veces: contar ambas da S/ 288; contar una, S/ 144.
   - *Sugerencia:* marcar ambas como "Revisar" y sumar solo una. Si las filas repetidas tienen horas o tarifas distintas, no sumar ninguna hasta corregirlas.
2. **Más de 40 horas:** ¿esas filas entran en el total mientras se revisan? En tu ejemplo, E-102 (Lima) tiene 45 horas, es decir, S/ 900.
   - *Sugerencia:* incluirlas en el total y mostrar aparte cuánto está "por revisar".
3. **Tarifa por hora:** ¿ya incluye el recargo por hora extra?
   - *Sugerencia:* asumir que sí y calcular el monto como Horas extra × Tarifa.
4. **Personas en más de una sede:** ¿el límite de 40 horas se aplica a la suma de todas las sedes o a cada una por separado?
   - *Sugerencia:* sumar todas las sedes, porque la regla dice "por persona".

**Afectan la forma de juntar los archivos**

5. **Versión de Excel:** ¿cuál usas (Microsoft 365, 2021, 2019, 2016, otra) y es en Windows o Mac? Para comprobar si tienes Power Query, mira si en la pestaña **Datos** aparece **Obtener datos** o **Nueva consulta**.
   - *Sugerencia:* asumir Microsoft 365 en Windows, con Power Query disponible.
6. **Contenido de los archivos:** ¿cada archivo trae solo el mes que se cierra o también meses anteriores? ¿Los tres tienen los mismos encabezados y una sola hoja con datos?
   - *Sugerencia:* asumir que traen solo el mes que se cierra, con los mismos encabezados y una sola hoja. Si repiten meses anteriores, hay que evitar que se cuenten dos veces.

Con tus respuestas te entrego la propuesta completa en el formato que pediste: pasos para juntar los reportes, validaciones, fórmulas, gráfico, prueba y tiempo ahorrado frente a las 4 horas actuales.
