# Biblioteca de prompts para automatización

[![Pruebas](https://github.com/joaquinlosvein17bv/prompts-automatizacion/actions/workflows/pruebas.yml/badge.svg)](https://github.com/joaquinlosvein17bv/prompts-automatizacion/actions/workflows/pruebas.yml)

Plantillas estandarizadas para **identificar tareas repetitivas** y **generar automatizaciones en Excel**, con pruebas y documentación de uso.

Cada plantilla es un prompt **fijo**: cualquier persona del equipo llena los datos entre `[corchetes]`, lo pega en su asistente de IA (Claude, ChatGPT, Copilot, Gemini…) y **siempre recibe la respuesta con el mismo formato**. Cada plantilla trae un ejemplo resuelto con su Excel listo para usar.

## Plantillas

| # | Plantilla | Para qué sirve | Ejemplo resuelto |
|---|---|---|---|
| 01 | [Automatizar una tarea manual en Excel](plantillas/01-automatizar-tarea-excel.md) | Convertir una tarea repetitiva en fórmulas, tabla dinámica, macro o Power Automate (en ese orden de preferencia). | [Facturas por cobrar](ejemplos/01-facturas-por-cobrar/) · Finanzas |
| 02 | [Inventario y priorización de tareas repetitivas](plantillas/02-inventario-tareas-repetitivas.md) | Decidir con números qué tareas automatizar primero. | [Inventario de tareas](ejemplos/02-inventario-tareas/) · Varias áreas |
| 03 | [Consolidar y validar reportes de varias fuentes](plantillas/03-consolidar-reportes.md) | Reemplazar el copiar y pegar de varios archivos por Power Query, validaciones y un resumen con gráficos. | [Horas extra de 3 sedes](ejemplos/03-horas-extra-sedes/) · RR.HH. |

## Cómo usar una plantilla

1. Abre la plantilla y copia el bloque de texto completo.
2. Reemplaza **solo** lo que está entre `[corchetes]`. No cambies el ROL, las INSTRUCCIONES, el FORMATO DE SALIDA ni las REGLAS: son lo que hace que la respuesta salga siempre igual.
3. En "Ejemplo de datos" pega 3 a 5 filas **sin información confidencial** (cambia nombres, montos o códigos si hace falta).
4. Pega el prompt en tu asistente de IA. Si falta información, la IA te va a preguntar antes de proponer algo (es una de las reglas).
5. Compara la respuesta con el ejemplo resuelto: debe tener las mismas secciones, en el mismo orden.
6. Antes de usar la solución con datos reales, sigue la sección **"Cómo probarlo antes de entregarlo"** de la respuesta.

## Los Excel de ejemplo

Cada Excel tiene una hoja **Instrucciones**, las hojas de datos con columnas calculadas, validaciones y colores, y una hoja **Resumen** con indicadores y gráficos. Todos los datos son ficticios.

**01 · Facturas por cobrar:** días de atraso, antigüedad de la deuda y resumen por cliente.

![Resumen de facturas por cobrar](docs/img/facturas-por-cobrar.png)

**02 · Inventario de tareas:** horas al mes por tarea, prioridad y Top 3 a automatizar.

![Resumen del inventario de tareas](docs/img/inventario-tareas.png)

**03 · Horas extra de 3 sedes:** consolidado con validación de duplicados y del límite de horas.

![Resumen de horas extra por sede](docs/img/horas-extra-sedes.png)

## Pruebas

Las pruebas automáticas corren en cada cambio (GitHub Actions) y verifican dos cosas:

- **Las plantillas** (`tests/test_plantillas.py`): cada plantilla tiene las secciones fijas en orden y sus `[corchetes]` solo en el CONTEXTO; cada ejemplo conserva todas las líneas fijas de su plantilla y no deja campos sin llenar; cada respuesta esperada tiene exactamente las secciones del FORMATO DE SALIDA.
- **Los Excel** (`tests/test_excels.py`): hojas y gráficos presentes, ninguna fórmula con error, y cada resultado que calculó Excel coincide con el mismo cálculo hecho en Python a partir de los datos de ejemplo.

Además, [`docs/guia-de-pruebas.md`](docs/guia-de-pruebas.md) explica cómo probar una plantilla con un asistente de IA antes de compartirla, y [`pruebas-claude/`](pruebas-claude/) tiene **la prueba real con Claude**: los 6 casos de la guía marcados ✅/❌, las 9 respuestas completas sin editar y las mejoras que salieron de ahí.

```bash
python -m venv .venv
.venv/Scripts/activate          # en Linux o macOS: source .venv/bin/activate
pip install -r requirements.txt
pytest
```

## Regenerar los Excel

Los Excel se generan con código (`herramientas/generar_excels.py`) a partir de los datos de `herramientas/datos_ejemplo.py`. Para regenerarlos se necesita Windows con Microsoft Excel, porque Excel recalcula las fórmulas y guarda los resultados que luego revisan las pruebas:

```bash
pip install -r requirements-generador.txt
python -m herramientas.generar_excels --recalc --previews
pytest
```

## Estructura

```text
plantillas/            prompts fijos listos para copiar
ejemplos/<n>/          prompt.md (lleno) · respuesta.md (esperada) · solución .xlsx
herramientas/          datos de ejemplo, generador de los Excel y prueba con Claude
tests/                 pruebas automáticas
pruebas-claude/        resultados de la prueba real con Claude
docs/                  guía de pruebas y vistas previas
```

## Licencia

[MIT](LICENSE)
