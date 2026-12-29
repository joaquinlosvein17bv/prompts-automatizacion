# Respuesta esperada · Ejemplo 01

> Respuesta de referencia para el prompt de [`prompt.md`](prompt.md). Sirve para comparar lo que devuelve tu asistente de IA: debe tener **las mismas secciones y en el mismo orden**. El Excel que implementa esta respuesta es [`facturas-por-cobrar.xlsx`](facturas-por-cobrar.xlsx).

## Resumen

Cada lunes se exportan las facturas de SAP y se calcula a mano cuántos días lleva vencida cada factura pendiente.
Después se suman los montos por cliente con calculadora y se envían por correo al jefe de cobranzas.

## Pasos automatizables vs. manuales (tabla)

| Paso actual | ¿Se automatiza? | Cómo |
|---|---|---|
| 1. Exportar las facturas de SAP a Excel | Manual (2 min) | Se mantiene: es un clic en SAP. |
| 2. Calcular los días de atraso | Sí | Fórmula en la columna G. |
| 3. Pintar de rojo las de más de 60 días | Sí | Formato condicional sobre el tramo de antigüedad. |
| 4. Sumar pendiente y vencido por cliente | Sí | Fórmulas `SUMAR.SI.CONJUNTO` en la hoja Resumen. |
| 5. Enviar los totales por correo | Revisión humana | Una persona revisa el Resumen y lo pega en el correo. No se automatiza el envío porque los montos deben revisarse antes. |

## Solución paso a paso

La opción más simple alcanza: **solo fórmulas de Excel** (no hace falta tabla dinámica, macro ni Power Automate).

1. En una hoja **Datos**, pega las columnas que exporta SAP: N° factura, Cliente, Fecha emisión, Fecha vencimiento, Monto (S/) y Estado.
2. Escribe la **fecha de corte** (el lunes del reporte) en la celda **B3**.
3. Agrega dos columnas calculadas: **Días de atraso** (G) y **Tramo** (H).
4. Aplica formato condicional a la columna Tramo: rojo para "Más de 60 días", naranja para "31-60 días", amarillo para "1-30 días" y verde para "Al día".
5. En una hoja **Resumen**, escribe la lista de clientes y usa las fórmulas de abajo para el pendiente, el vencido y la cantidad de facturas vencidas de cada uno.
6. Agrega un gráfico de columnas (pendiente vs. vencido por cliente) y uno circular (deuda por antigüedad).
7. Cada lunes solo pegas la nueva exportación, cambias la fecha de corte y revisas el Resumen.

## Fórmulas / código

Fórmulas para Excel en español (separador `;`). Si tu Excel está en inglés, el archivo de ejemplo ya las trae: `SI`=`IF`, `SUMAR.SI.CONJUNTO`=`SUMIFS`, `CONTAR.SI.CONJUNTO`=`COUNTIFS`, `SI.ERROR`=`IFERROR`.

```text
G5  =SI(F5="Pendiente";MAX(0;$B$3-D5);0)
```
Días de atraso: si la factura está pendiente, resta la fecha de vencimiento a la fecha de corte; nunca da negativo.

```text
H5  =SI(F5="Pagada";"Pagada";SI(G5=0;"Al día";SI(G5<=30;"1-30 días";SI(G5<=60;"31-60 días";"Más de 60 días"))))
```
Tramo: clasifica cada factura según sus días de atraso.

```text
Resumen!C10  =SUMAR.SI.CONJUNTO(Datos!$E$5:$E$500;Datos!$B$5:$B$500;$B10;Datos!$F$5:$F$500;"Pendiente")
```
Pendiente del cliente escrito en B10.

```text
Resumen!D10  =SUMAR.SI.CONJUNTO(Datos!$E$5:$E$500;Datos!$B$5:$B$500;$B10;Datos!$F$5:$F$500;"Pendiente";Datos!$G$5:$G$500;">0")
```
Vencido del cliente: lo pendiente que ya pasó su fecha de vencimiento.

```text
Resumen!E10  =CONTAR.SI.CONJUNTO(Datos!$B$5:$B$500;$B10;Datos!$F$5:$F$500;"Pendiente";Datos!$G$5:$G$500;">0")
```
Cantidad de facturas vencidas del cliente.

```text
Resumen!H5  =SI.ERROR(F5/D5;0)
```
Porcentaje del pendiente que ya está vencido (evita el error si no hay pendiente).

Los rangos llegan hasta la fila 500 para que una exportación más larga también se sume. Si pegas más filas, copia las fórmulas de G y H hasta la última fila.

## Cómo probarlo antes de entregarlo

1. **Prueba con 3 facturas que ya conoces:** con fecha de corte 14/12/2026, F001-0101 (vence 10/10/2026) debe dar **65 días** y "Más de 60 días"; F001-0108 (vence 10/12/2026) **4 días** y "1-30 días"; F001-0109 (vence 20/12/2026) **0 días** y "Al día".
2. **Una pagada nunca suma:** F001-0102 está pagada; debe mostrar 0 días y "Pagada", y no aparecer en el pendiente de Distribuidora Sur EIRL.
3. **Cuadre de totales:** el total de la tabla Por cliente debe ser igual a la tarjeta "Pendiente de cobro"; la suma de los 4 tramos también.
4. **Compara con una semana hecha a mano:** usa el archivo de un lunes anterior y verifica que los totales por cliente coinciden con los del correo que se envió ese día.
5. **Cambia la fecha de corte** a una semana después y confirma que los días de atraso suben 7 en las facturas vencidas.

Con los datos de ejemplo completos (12 facturas) el Resumen debe mostrar: total facturado **S/ 46,895.50**, pendiente **S/ 39,795.50**, vencido **S/ 31,025.50** (**78.0 %**).

## Tiempo ahorrado estimado

| | Hoy | Con la plantilla |
|---|---|---|
| Por semana | 90 min | 15 min (exportar, pegar, revisar el Resumen y enviar) |
| Por mes (4 lunes) | 6 h | 1 h |

**Ahorro estimado: unas 5 horas al mes**, además de evitar errores de suma con calculadora. La estimación usa los 90 minutos por semana indicados en el prompt.
