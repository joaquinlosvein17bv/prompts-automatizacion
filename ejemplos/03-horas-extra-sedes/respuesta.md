# Respuesta esperada · Ejemplo 03

> Respuesta de referencia para el prompt de [`prompt.md`](prompt.md). Sirve para comparar lo que devuelve tu asistente de IA: debe tener **las mismas secciones y en el mismo orden**. El Excel que implementa esta respuesta es [`horas-extra-sedes.xlsx`](horas-extra-sedes.xlsx).

## Resumen

Cada mes llegan 3 archivos de horas extra (Lima, Arequipa y Trujillo) que se copian y pegan en un archivo general.
Ahí se buscan errores a ojo y se arma a mano el resumen de horas y montos para el jefe de RR.HH.

## Cómo se juntan los reportes

Con **Power Query** (viene incluido en Excel 2016 o más nuevo), sin copiar y pegar:

1. Guarda los 3 archivos del mes en una misma carpeta, por ejemplo `HorasExtra\2026-12`.
2. En Excel: **Datos → Obtener datos → Desde archivo → Desde carpeta** y elige esa carpeta.
3. Pulsa **Combinar y transformar datos** y elige la hoja que tienen en común.
4. Revisa que las columnas sean las 6 del reporte (Sede, Mes, Código empleado, Área, Horas extra, Tarifa por hora) y que "Horas extra" y "Tarifa por hora" sean números.
5. **Cerrar y cargar en → Tabla** en la hoja **Consolidado**.
6. Cada mes siguiente: reemplaza los archivos en la carpeta y pulsa **Datos → Actualizar todo**.

Si no tienes Power Query, pega las filas de cada sede una debajo de otra en la tabla Consolidado; las validaciones y el resumen funcionan igual.

## Validaciones (tabla regla → columna)

| Regla del negocio | Columna | Qué marca |
|---|---|---|
| No puede haber dos filas de la misma persona, sede y mes | H · Validación | "Revisar: duplicado" en la segunda fila repetida (la primera queda OK) |
| Más de 40 horas extra al mes por persona se revisa | H · Validación | "Revisar: supera el límite" |
| Todo lo demás | H · Validación | "OK" |

El límite de 40 horas está en la hoja **Parámetros** (celda B4), así se cambia sin tocar fórmulas. Las filas duplicadas **no se suman**; las que superan el límite **sí se suman**, pero quedan marcadas para que alguien las apruebe.

## Fórmulas del resumen

Fórmulas para Excel en español (separador `;`). En el archivo de ejemplo están en su versión en inglés (`SI`=`IF`, `CONTAR.SI.CONJUNTO`=`COUNTIFS`, `SUMAR.SI.CONJUNTO`=`SUMIFS`, `CONTAR.SI`=`COUNTIF`).

```text
Consolidado!G5  =E5*F5
```
Monto de la fila: horas extra × tarifa por hora.

```text
Consolidado!H5  =SI(CONTAR.SI.CONJUNTO($A$5:A5;A5;$B$5:B5;B5;$C$5:C5;C5)>1;"Revisar: duplicado";SI(E5>Parámetros!$B$4;"Revisar: supera el límite";"OK"))
```
Validación: cuenta cuántas veces apareció la misma sede, mes y empleado hasta esa fila; si ya apareció, es duplicado. Si no, compara las horas con el límite.

```text
Resumen!C10  =SUMAR.SI.CONJUNTO(Consolidado!$E$5:$E$500;Consolidado!$A$5:$A$500;C$9;Consolidado!$B$5:$B$500;$B10;Consolidado!$H$5:$H$500;"<>Revisar: duplicado")
```
Horas de la sede escrita en la fila 9 para el mes escrito en la columna B, sin contar duplicados. Se copia a toda la matriz sede × mes.

```text
Resumen!C17  =SUMAR.SI.CONJUNTO(Consolidado!$G$5:$G$500;Consolidado!$A$5:$A$500;$B17;Consolidado!$H$5:$H$500;"<>Revisar: duplicado")
```
Monto a pagar de cada sede, sin duplicados.

```text
Resumen!F5  =CONTAR.SI(Consolidado!$H$5:$H$500;"Revisar*")
```
Cuántas filas necesitan revisión (el `*` cuenta cualquier texto que empiece con "Revisar").

## Gráfico recomendado

- **Gráfico de líneas "Tendencia de horas extra por sede"**: un mes por punto y una línea por sede. Muestra de un vistazo si alguna sede está creciendo; en el ejemplo, Lima pasa de 30 a 61 horas.
- **Gráfico de columnas "Monto a pagar por sede"**: compara cuánto se paga en cada sede.

Ambos están en la hoja Resumen y se actualizan solos.

## Cómo probarlo antes de entregarlo

1. **El duplicado no se suma:** la fila repetida de Arequipa · 2026-11 · E-201 debe decir "Revisar: duplicado" y Arequipa en 2026-11 debe sumar **21 horas** (no 30).
2. **El límite funciona:** Lima · 2026-12 · E-102 tiene 45 horas y debe decir "Revisar: supera el límite". Si cambias el límite a 50 en Parámetros, debe pasar a "OK".
3. **Cuadre de totales:** el total de la matriz debe ser igual a la tarjeta "Horas extra válidas", y la suma de los montos por sede igual a "Monto a pagar".
4. **Compara con un mes hecho a mano:** carga los archivos de un mes anterior y verifica que el total por sede coincide con el resumen que se entregó.

Con los datos de ejemplo completos (19 filas) el Resumen debe mostrar: **261 horas válidas**, **S/ 4,866.00** a pagar y **2 filas a revisar** (1 duplicado y 1 sobre el límite).

## Tiempo ahorrado estimado

| | Hoy | Con Power Query + plantilla |
|---|---|---|
| Por mes | 4 h | 30 min (guardar los archivos, actualizar y revisar las filas marcadas) |

**Ahorro estimado: unas 3.5 horas al mes**, además de que los duplicados ya no dependen de encontrarlos a ojo. La estimación usa las 4 horas al mes indicadas en el prompt.
