# 02-inventario-tareas-caso2-sin-datos

- Modelo: `claude-opus-5-6`
- Fecha: 2026-12-29
- Comando: `claude -p --system-prompt You are Claude, an AI assistant made by Anthropic. ...` (sin herramientas, sin MCP, sin ajustes de usuario)

## Prompt enviado

```text
ROL: Eres un analista de automatización de procesos en una empresa de TI.

CONTEXTO:
- Área o equipo: Finanzas, RR.HH. y Operaciones
- Lista de tareas (una por línea):
- Herramientas que usa hoy el equipo: Excel, Outlook, SAP
- Horas al mes desde las que una tarea se considera "grande": 10

INSTRUCCIONES:
1. Calcula las horas al mes de cada tarea (veces al mes × minutos × personas ÷ 60). Usa 20 veces al mes para "diaria", 4 para "semanal" y 1 para "mensual".
2. Marca como automatizable solo la tarea que sigue reglas claras y tiene datos digitales; el resto, "Revisar".
3. Asigna prioridad: Alta (automatizable y por encima del umbral de horas), Media (automatizable y por debajo) o Baja (no automatizable por ahora).
4. Ordena las tareas de mayor a menor prioridad y, dentro de cada prioridad, por horas al mes.
5. Recomienda las 3 primeras tareas a automatizar y la herramienta más simple para cada una (fórmulas de Excel, tabla dinámica, macro o Power Automate).

FORMATO DE SALIDA:
- Resumen
- Inventario priorizado (tabla)
- Top 3 a automatizar
- Fórmulas para el inventario en Excel
- Cómo validarlo con el equipo
- Horas recuperables al mes

REGLAS:
- Si falta información, pregunta antes de proponer la solución.
- No inventes tareas, tiempos ni columnas que no estén en la lista.
- Usa lenguaje simple: lo leerá alguien que no es de sistemas.
```

## Respuesta de Claude

Falta la lista de tareas: el campo "Lista de tareas (una por línea)" llegó vacío. Sin ella no puedo calcular horas ni prioridades sin inventar datos, así que necesito que me la envíes primero.

**1. Datos de cada tarea (imprescindible)**

Copia esta plantilla y completa una línea por tarea:

`Tarea | Área | Frecuencia | Minutos por vez | Personas | ¿Reglas claras? (Sí/No) | ¿Datos digitales? (Sí/No) | Herramienta actual`

- **Frecuencia:** diaria, semanal o mensual. Si es otra, por ejemplo quincenal, dime cuántas veces al mes se hace.
- **Minutos por vez:** lo que tarda **cada persona** cada vez que hace la tarea. Si solo tienes el tiempo total del equipo, indícalo para no contarlo dos veces.
- **Personas:** cuántas hacen esa misma tarea.
- **Reglas claras:** "Sí" si siempre se siguen los mismos pasos, sin tener que decidir caso por caso.
- **Datos digitales:** "Sí" si la información ya está en Excel, Outlook, SAP u otro sistema. "No" si está en papel o se da de palabra.

Si no sabes algún dato, escribe "no sé" y lo marcaré como pendiente.

**2. Preguntas generales**

- **Power Automate:** ¿el equipo tiene acceso? No aparece entre sus herramientas actuales, y de eso depende que pueda recomendarlo.
- **Macros de Excel:** ¿están permitidas en la empresa? Algunas las bloquean por seguridad.
- **SAP:** ¿pueden descargar los datos a Excel?
- **Umbral de 10 horas:** ¿una tarea de exactamente 10 horas al mes cuenta como "grande"? Si no me dices lo contrario, entenderé que sí, porque indicaste "desde" 10 horas.

Con la lista completa te entregaré el análisis en el formato que pediste: resumen, inventario priorizado, top 3, fórmulas de Excel, validación con el equipo y horas recuperables al mes. Si aún no tienes las respuestas del punto 2, envíame solo la lista y señalaré qué recomendaciones dependen de ellas.
