# Ejemplo 03 · Horas extra de 3 sedes (RR.HH.)

Plantilla usada: [`plantillas/03-consolidar-reportes.md`](../../plantillas/03-consolidar-reportes.md).
Solo cambian los datos entre corchetes; el resto del prompt queda igual. Los datos son ficticios.

- Respuesta esperada: [`respuesta.md`](respuesta.md)
- Solución lista para usar: [`horas-extra-sedes.xlsx`](horas-extra-sedes.xlsx)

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
