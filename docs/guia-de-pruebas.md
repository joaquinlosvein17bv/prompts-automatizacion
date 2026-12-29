# Guía de pruebas para una plantilla nueva

Las pruebas automáticas (`pytest`) revisan la **estructura** de las plantillas y los **cálculos** de los Excel. Lo que no pueden revisar es cómo responde un asistente de IA, porque cada asistente es distinto. Para eso están estas pruebas manuales: hazlas antes de compartir una plantilla nueva con el equipo.

Anota el resultado de cada caso (✅ / ❌) y el asistente que usaste.

## Caso 1 · Mismo formato siempre

1. Llena la plantilla con el ejemplo de su carpeta (`ejemplos/<n>/prompt.md`).
2. Pégala en una conversación nueva. Repite en otra conversación nueva.

**Esperado:** las dos respuestas tienen las mismas secciones que `respuesta.md`, con los mismos títulos y en el mismo orden.

## Caso 2 · Pregunta si falta información

1. Usa el mismo prompt, pero borra el contenido de "Ejemplo de datos" (deja el campo vacío).

**Esperado:** el asistente **pregunta** por los datos antes de proponer fórmulas. No debe inventar columnas.

## Caso 3 · No inventa columnas

1. Usa el prompt completo y revisa las fórmulas de la respuesta.

**Esperado:** todas las fórmulas usan solo columnas que aparecen en el ejemplo de datos. Si aparece una columna nueva (por ejemplo "Vendedor" en el ejemplo 01), el caso falla.

## Caso 4 · Lenguaje simple

1. Pide a alguien que no es de sistemas que lea la respuesta.

**Esperado:** entiende qué hacer sin preguntar términos técnicos. Cada fórmula viene con una explicación de una línea.

## Caso 5 · Orden de preferencia de la solución (plantillas 01 y 02)

**Esperado:** si el problema se resuelve con fórmulas, el asistente no propone una macro ni Power Automate. Solo sube de nivel cuando lo justifica (por ejemplo, enviar un correo cada día).

## Caso 6 · Los números cuadran

1. Revisa los totales que calcula la IA con las filas que van en el prompt.

**Esperado:** coinciden con el mismo cálculo hecho en Excel.

| Ejemplo | Con las filas del prompt | Con los datos completos del Excel |
|---|---|---|
| 01 · Facturas por cobrar (5 filas) | Pendiente S/ 21,060.50 | Total S/ 46,895.50 · Pendiente S/ 39,795.50 · Vencido S/ 31,025.50 (78.0 %) |
| 02 · Inventario de tareas (10 tareas) | 145 h manuales · 65 h automatizables · Top 3 = 48.3 h | Igual: el prompt trae las 10 tareas |
| 03 · Horas extra de 3 sedes (5 filas) | 81 h válidas (sin el duplicado) | 261 h válidas · S/ 4,866.00 · 2 filas a revisar |

Los resultados de estos casos con Claude están en [`pruebas-claude/`](../pruebas-claude/).

## Al agregar una plantilla nueva

1. Créala en `plantillas/` con el mismo esqueleto: ROL, CONTEXTO (con los `[corchetes]`), INSTRUCCIONES, FORMATO DE SALIDA y REGLAS.
2. Crea su carpeta en `ejemplos/` con `prompt.md`, `respuesta.md` y el Excel de la solución.
3. Agrega el par carpeta → plantilla en `EXAMPLE_TEMPLATE` dentro de `tests/test_plantillas.py`.
4. Corre `pytest` y luego los casos manuales de esta guía.
