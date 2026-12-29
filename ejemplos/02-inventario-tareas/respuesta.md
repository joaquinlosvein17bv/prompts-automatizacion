# Respuesta esperada · Ejemplo 02

> Respuesta de referencia para el prompt de [`prompt.md`](prompt.md). Sirve para comparar lo que devuelve tu asistente de IA: debe tener **las mismas secciones y en el mismo orden**. El Excel que implementa esta respuesta es [`inventario-tareas.xlsx`](inventario-tareas.xlsx).

## Resumen

Las 10 tareas suman **145 horas al mes** de trabajo manual; **65 horas** (45 %) corresponden a tareas que siguen reglas claras y ya tienen datos digitales, así que se pueden automatizar.
Hay **2 tareas de prioridad Alta**. Las 3 primeras del ranking suman **48.3 horas al mes**.

## Inventario priorizado (tabla)

| Orden | Área | Tarea | Horas al mes | Automatizable | Prioridad |
|---|---|---|---|---|---|
| 1 | Finanzas | Conciliar pagos del banco con facturas | 30.0 | Sí | Alta |
| 2 | Operaciones | Cruzar pedidos de SAP con despachos | 10.0 | Sí | Alta |
| 3 | Operaciones | Enviar reporte diario de despachos por correo | 8.3 | Sí | Media |
| 4 | RR.HH. | Registrar asistencia desde el marcador | 6.7 | Sí | Media |
| 5 | Finanzas | Preparar reporte de cuentas por cobrar | 6.0 | Sí | Media |
| 6 | RR.HH. | Consolidar horas extra de las sedes | 4.0 | Sí | Media |
| 7 | Operaciones | Responder consultas de estado de pedido | 40.0 | Revisar | Baja |
| 8 | Operaciones | Actualizar stock en Excel desde guías en papel | 20.0 | Revisar | Baja |
| 9 | RR.HH. | Evaluar candidatos después de la entrevista | 16.0 | Revisar | Baja |
| 10 | Finanzas | Revisar gastos de viaje con boletas en papel | 4.0 | Revisar | Baja |

Ojo: "Responder consultas de estado de pedido" es la que más horas consume (40 h), pero queda en Baja porque no sigue reglas claras. Antes de automatizarla hay que definir qué respuestas se dan y en qué casos.

## Top 3 a automatizar

1. **Conciliar pagos del banco con facturas (30 h/mes) → fórmulas de Excel.** Pegar el extracto del banco y la lista de facturas en dos hojas y marcar cada pago con `CONTAR.SI.CONJUNTO` (¿existe una factura con ese monto y cliente?). Las que no cuadran quedan para revisión humana.
2. **Cruzar pedidos de SAP con despachos (10 h/mes) → fórmulas de Excel.** Pegar las dos exportaciones y usar `COINCIDIR` para marcar los pedidos sin despacho.
3. **Enviar reporte diario de despachos por correo (8.3 h/mes) → Power Automate.** El reporte ya está en Excel; un flujo programado lo envía cada mañana. Se usa Power Automate porque el paso que consume tiempo es el envío diario del correo, que las fórmulas no pueden hacer.

## Fórmulas para el inventario en Excel

Fórmulas para Excel en español (separador `;`), fila 5 de la hoja **Inventario**. Las columnas A a G son los datos de la lista.

```text
H5  =INDICE(Parámetros!$B$5:$B$7;COINCIDIR(C5;Parámetros!$A$5:$A$7;0))
```
Veces al mes: busca la frecuencia (Diaria / Semanal / Mensual) en la tabla de parámetros.

```text
I5  =REDONDEAR(H5*D5*E5/60;1)
```
Horas al mes: veces al mes × minutos × personas ÷ 60, con un decimal.

```text
J5  =SI(Y(F5="Sí";G5="Sí");"Sí";"Revisar")
```
Automatizable solo si tiene reglas claras **y** datos digitales.

```text
K5  =SI(J5="Sí";SI(I5>=Parámetros!$B$10;"Alta";"Media");"Baja")
```
Prioridad según el umbral de horas guardado en Parámetros!B10 (10 horas).

```text
L5  =SI(K5="Alta";2000;SI(K5="Media";1000;0))+I5
```
Puntaje para ordenar: primero la prioridad y, dentro de ella, las horas.

```text
M5  =JERARQUIA(L5;$L$5:$L$500;0)
```
Orden en el ranking (1 = la primera a automatizar).

```text
Resumen!C23  =INDICE(Inventario!$B$5:$B$500;COINCIDIR($B23;Inventario!$M$5:$M$500;0))
```
Nombre de la tarea que ocupa el puesto escrito en B23 (1, 2 o 3).

## Cómo validarlo con el equipo

1. **Revisa los tiempos con quien hace cada tarea:** pide que cronometre una semana; si los minutos cambian, solo actualiza la columna D y el ranking se recalcula.
2. **Confirma las reglas claras:** pregunta "¿dos personas distintas harían esta tarea exactamente igual?". Si la respuesta es no, deja "No" en la columna F.
3. **Comprueba un cálculo a mano:** Conciliar pagos = 20 veces × 45 min × 2 personas ÷ 60 = **30 horas**. Debe coincidir con la columna I.
4. **Prueba el umbral:** cambia Parámetros!B10 de 10 a 12; "Cruzar pedidos de SAP con despachos" (10 h) debe pasar de Alta a Media.
5. **Muestra el Top 3 al jefe del área** antes de empezar y acuerda cuál se automatiza primero.

## Horas recuperables al mes

| | Horas al mes |
|---|---|
| Top 3 recomendado | 48.3 |
| Todas las tareas automatizables | 65.0 |
| Total de trabajo manual hoy | 145.0 |

Son **máximos**: cada automatización todavía necesita unos minutos de revisión humana, así que el ahorro real será algo menor. Se calcula solo con los tiempos de la lista.
