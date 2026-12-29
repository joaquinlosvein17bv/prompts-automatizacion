# 03-horas-extra-sedes-caso1-corrida2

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

Con lo que enviaste alcanza para proponer la solución. Quedan tres puntos por confirmar, y al final indico qué cambiaría con cada uno.

## Resumen
**Proceso actual:** cada mes llegan por correo 3 archivos de Excel, uno por sede, y sus filas se copian y pegan en un archivo general.
Luego se buscan errores a ojo y se arma a mano el resumen para el jefe de RR.HH. (unas 4 horas al mes).

**Propuesta:** guardar los archivos en una carpeta y pulsar **Actualizar todo**. Excel junta las filas, marca lo que se debe revisar y recalcula el resumen.

## Cómo se juntan los reportes

**Configuración (una sola vez, con Power Query)**
1. Crea una carpeta solo para estos reportes y guarda ahí los 3 archivos. La hoja debe llamarse igual en todos, y los encabezados también deben coincidir.
2. En un Excel nuevo, ve a **Datos > Obtener datos > De un archivo > De una carpeta** y elige la carpeta.
3. Pulsa **Combinar y transformar datos** y selecciona la hoja.
4. En el editor:
   - Quita la columna con el nombre del archivo.
   - En Sede y Código empleado, usa **Transformar > Formato > Recortar** para quitar espacios sobrantes.
   - Pon **Mes** como Fecha. `2026-10` debe quedar como 01/10/2026.
   - Pon Horas extra y Tarifa como Número decimal.
   - **No quites duplicados**, porque la validación debe mostrarlos.
5. Pulsa **Cerrar y cargar** y nombra la tabla `Consolidado` en **Diseño de tabla**.
6. Da a la columna Mes el formato personalizado `aaaa-mm`.

**Cada mes**
1. Guarda los archivos nuevos con nombres distintos, por ejemplo `Lima_2026-12.xlsx`, sin borrar los anteriores.
2. Pulsa **Datos > Actualizar todo**.

**Si no tienes Power Query, pero sí Excel 365:** abre los 3 archivos y usa esta fórmula, ajustando los nombres:

```
=LET(t,APILARV([Lima.xlsx]Hoja1!A2:F500,[Arequipa.xlsx]Hoja1!A2:F500,[Trujillo.xlsx]Hoja1!A2:F500),FILTRAR(t,INDICE(t,,1)<>""))
```

En ese caso, las fórmulas siguientes deben usar rangos en lugar de `Consolidado`.

## Validaciones
Agrega estas columnas a la derecha de `Consolidado`:

| Regla | Columna | Fórmula |
|---|---|---|
| Más de 40 horas extra al mes por persona | **Valida horas** | `=SI(SUMAR.SI.CONJUNTO([Horas extra],[Código empleado],[@[Código empleado]],[Mes],[@Mes])>40,"Revisar","OK")` |
| Persona repetida en la misma sede y mes | **Valida duplicado** | `=SI(CONTAR.SI.CONJUNTO([Sede],[@Sede],[Mes],[@Mes],[Código empleado],[@[Código empleado]])>1,"Revisar","OK")` |

La primera suma todas las filas de la persona en el mes, aunque aparezca en más de una sede.

**Corrige los errores en el archivo de la sede, no en `Consolidado`**, porque al actualizar se perdería el cambio.

## Fórmulas del resumen
Si tu Excel separa con punto y coma, cambia `,` por `;`.

**Horas por sede y mes.** En la hoja `Resumen`, escribe las sedes en A5:A7 y los meses desde B4 hacia la derecha. En B5:

```
=SUMAR.SI.CONJUNTO(Consolidado[Horas extra],Consolidado[Sede],$A5,Consolidado[Mes],B$4)
```

Pásala a las demás celdas con **copiar y pegar**, no arrastrando, porque al arrastrar cambian las columnas. Agrega los totales con `SUMA`.

**Monto por sede.** Escribe el primer mes por pagar en B10 y el último en B11 (el mismo si es uno solo). Pon las sedes en A14:A16.

- **Monto total (B14):**
```
=SUMAPRODUCTO((Consolidado[Sede]=$A14)*(Consolidado[Mes]>=$B$10)*(Consolidado[Mes]<=$B$11)*Consolidado[Horas extra]*Consolidado[Tarifa por hora (S/)])
```
- **Monto sin observaciones (C14):**
```
=SUMAPRODUCTO((Consolidado[Sede]=$A14)*(Consolidado[Mes]>=$B$10)*(Consolidado[Mes]<=$B$11)*(Consolidado[Valida horas]="OK")*(Consolidado[Valida duplicado]="OK")*Consolidado[Horas extra]*Consolidado[Tarifa por hora (S/)])
```
- **Monto por revisar (D14):** `=B14-C14`

Copia las tres hacia abajo.

## Gráfico recomendado
Usa **columnas agrupadas**, con los meses en el eje horizontal, las horas extra en el vertical y un color por sede. Así se ve qué sede tuvo más horas y cómo cambió cada mes. Deja el monto en su tabla, para no mezclar horas con soles.

## Cómo probarlo antes de entregarlo
1. Carga las 5 filas de ejemplo, con B10 = 2026-10 y B11 = 2026-12. Debe salir:

| Sede | Horas | Monto total | Sin observaciones | Por revisar |
|---|---:|---:|---:|---:|
| Lima | 57 | S/ 1,116 | S/ 216 | S/ 900 |
| Arequipa | 18 | S/ 288 | S/ 0 | S/ 288 |
| Trujillo | 15 | S/ 300 | S/ 300 | S/ 0 |
| **Total** | **90** | **S/ 1,704** | **S/ 516** | **S/ 1,188** |

2. Comprueba que E-102 salga "Revisar" en horas y las dos filas de E-201 en duplicado.
3. Borra una fila de E-201 en el archivo de origen y actualiza. Arequipa debe bajar a 9 horas y S/ 144, sin observaciones.
4. Repite un mes ya cerrado y compáralo con tu resumen manual.

## Tiempo ahorrado estimado
Son supuestos míos sobre tu trabajo mensual, no mediciones:

| Tarea | Tiempo nuevo |
|---|---:|
| Guardar archivos y actualizar | 10 min |
| Revisar filas marcadas y corregir | 25 min |
| Comprobar y enviar el resumen | 10 min |
| **Total** | **45 min** |

**Ahorro: unas 3 h 15 min al mes** (de 4 h a 45 min), sin contar la configuración inicial. Depende sobre todo de cuántas filas salgan marcadas, así que conviene medir el primer mes.

## Por confirmar
1. **¿La tarifa ya incluye el recargo por hora extra?** Asumí que sí: monto = horas × tarifa. Si no, el monto quedaría por debajo de lo correcto.
2. **¿Las filas "Revisar" se pagan antes de resolverse?** Por eso separé los montos. La respuesta define cuál se entrega como "monto a pagar".
3. **¿Qué versión de Excel usas, y es Windows o Mac?** Power Query viene incluido en Excel para Windows desde 2016; en Mac los pasos pueden variar.
