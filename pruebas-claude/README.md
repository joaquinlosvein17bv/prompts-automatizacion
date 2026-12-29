# Prueba real con Claude

Resultados de los 6 casos de la [guía de pruebas](../docs/guia-de-pruebas.md) al usar las 3 plantillas con Claude.

- **Modelo:** `claude-opus-5-6`, usado a través de Claude Code (`claude -p`).
- **Fecha:** 29/12/2026.
- **Condiciones:** conversación nueva en cada corrida, system prompt mínimo (*"You are Claude, an AI assistant made by Anthropic."*), sin herramientas, sin servidores MCP y sin ajustes de usuario, desde una carpeta vacía. Así la respuesta sale del modelo y del prompt, sin instrucciones extra.
- **Corridas:** por cada plantilla, 2 con el prompt del ejemplo (caso 1) y 1 con los datos de ejemplo borrados (caso 2). Son 9 conversaciones en total.
- **Evidencia:** las respuestas completas, sin editar, están en [`2026-12-29/`](2026-12-29/). Las comprobaciones automáticas están en [`resultados.json`](2026-12-29/resultados.json).
- **Cómo repetirla:** `python -m herramientas.probar_con_claude`.

## Resultados

| Caso | 01 · Facturas | 02 · Inventario | 03 · Horas extra |
|---|---|---|---|
| 1 · Mismo formato siempre | ❌ | ✅ | ❌ |
| 2 · Pregunta si falta información | ✅ | ✅ | ✅ |
| 3 · No inventa columnas | ✅ | ✅ | ✅ |
| 4 · Lenguaje simple | ⏳ | ⏳ | ⏳ |
| 5 · Orden de preferencia de la solución | ✅ | ✅ | — |
| 6 · Los números cuadran | — | ✅ | — |

✅ cumple · ❌ no cumple · ⏳ pendiente · — no aplica

## Detalle por caso

**Caso 1 · Mismo formato siempre**
- **01 ❌:** la corrida 1 respetó las 6 secciones. En la corrida 2, Claude tituló "Fórmulas" en vez de "Fórmulas / código" y agregó al final una sección "Por confirmar" que no pide el formato.
- **02 ✅:** las dos corridas tienen las 6 secciones con sus títulos y en orden.
- **03 ❌:** la corrida 2 respetó las 7 secciones. En la corrida 1, Claude **no entregó la solución**: primero hizo 6 preguntas, por ejemplo si las filas duplicadas se pagan una vez o ninguna, o si las de más de 40 horas entran en el total. Sigue la regla "si falta información, pregunta", pero muestra que la plantilla deja dudas abiertas (ver Mejoras detectadas).

**Caso 2 · Pregunta si falta información:** en los 3 casos dijo que el campo de datos llegó vacío, pidió los datos y no propuso ninguna fórmula.

**Caso 3 · No inventa columnas:** en las 6 corridas completas, las fórmulas usan solo las columnas del ejemplo. Las columnas nuevas que agrega son calculadas a partir de ellas, como "Días vencidos" o "Valida duplicado"; no agrega columnas de datos que no existan.

**Caso 4 · Lenguaje simple:** pendiente. Este caso lo tiene que hacer una persona que no sea de sistemas leyendo las respuestas; no se puede verificar con un programa.

**Caso 5 · Orden de preferencia:**
- **01:** las dos corridas dicen "bastan las fórmulas de Excel, sin macro ni Power Automate".
- **02:** usa fórmulas para las dos primeras tareas, y Power Automate solo para el envío diario del correo, con la macro como alternativa.
- **03:** no aplica, porque esa plantilla pide Power Query primero (la corrida 2 así lo hizo).

**Caso 6 · Los números cuadran:** en 02, las dos corridas dan **145 h** manuales, **65 h** automatizables y **48.3 h** del Top 3, igual que el Excel. Las plantillas 01 y 03 piden fórmulas y no totales, así que no aplica.

## Mejoras detectadas

1. **Separador de fórmulas.** En la corrida 2 de 01, Claude escribió funciones en español con coma (`=SI(F2="Pendiente",MAX(0,...))`). En un Excel en español eso da error, porque usa punto y coma. Mejora: agregar al CONTEXTO un campo `Versión e idioma de Excel`.
2. **Qué hacer con las filas marcadas.** En 03, Claude preguntó si los duplicados y los excesos se pagan. En la corrida que sí respondió, decidió por su cuenta excluir las dos filas del duplicado y también la de más de 40 horas, así que su total no coincide con la regla del Excel de referencia. Mejora: agregar al CONTEXTO `Qué hacer con las filas marcadas: [sumar / no sumar / sumar y avisar]`.
3. **Secciones extra.** Claude a veces agrega "Por confirmar" o "Supuestos". Mejora: en REGLAS, decir que los supuestos van dentro de "Resumen" y que no se agregan secciones.
