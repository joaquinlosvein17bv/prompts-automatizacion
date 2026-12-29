"""Fictitious sample data shared by the workbook generator and the tests.

All names, codes and amounts are invented for demonstration purposes.
Keeping the data in one module lets the tests recompute every expected
result in Python and compare it with the values Excel calculated.
"""

from datetime import date

# ---------------------------------------------------------------------------
# Example 01 - Accounts receivable follow-up (Finanzas)
# ---------------------------------------------------------------------------
CUTOFF_DATE = date(2026, 12, 14)

INVOICE_HEADERS = [
    "N° factura", "Cliente", "Fecha emisión", "Fecha vencimiento",
    "Monto (S/)", "Estado",
]

INVOICES = [
    ("F001-0101", "Comercial Andina SAC", date(2026, 9, 10), date(2026, 10, 10), 4850.00, "Pendiente"),
    ("F001-0102", "Distribuidora Sur EIRL", date(2026, 9, 18), date(2026, 10, 18), 2300.00, "Pagada"),
    ("F001-0103", "Tecnología Lima SA", date(2026, 10, 2), date(2026, 11, 1), 7920.50, "Pendiente"),
    ("F001-0104", "Servicios Norte SAC", date(2026, 10, 5), date(2026, 11, 4), 1450.00, "Pagada"),
    ("F001-0105", "Comercial Andina SAC", date(2026, 10, 15), date(2026, 11, 14), 3600.00, "Pendiente"),
    ("F001-0106", "Distribuidora Sur EIRL", date(2026, 10, 22), date(2026, 11, 21), 5275.00, "Pendiente"),
    ("F001-0107", "Tecnología Lima SA", date(2026, 11, 3), date(2026, 12, 3), 2980.00, "Pendiente"),
    ("F001-0108", "Servicios Norte SAC", date(2026, 11, 10), date(2026, 12, 10), 6400.00, "Pendiente"),
    ("F001-0109", "Comercial Andina SAC", date(2026, 11, 20), date(2026, 12, 20), 1890.00, "Pendiente"),
    ("F001-0110", "Distribuidora Sur EIRL", date(2026, 11, 25), date(2026, 12, 25), 4120.00, "Pendiente"),
    ("F001-0111", "Tecnología Lima SA", date(2026, 12, 1), date(2026, 12, 31), 3350.00, "Pagada"),
    ("F001-0112", "Servicios Norte SAC", date(2026, 12, 5), date(2027, 1, 4), 2760.00, "Pendiente"),
]

AGING_BUCKETS = ["Al día", "1-30 días", "31-60 días", "Más de 60 días"]


def days_overdue(due: date, status: str, cutoff: date = CUTOFF_DATE) -> int:
    """Days past due for a pending invoice; 0 when paid or not yet due."""
    if status != "Pendiente":
        return 0
    return max(0, (cutoff - due).days)


def aging_bucket(days: int, status: str) -> str:
    """Aging bucket label used by the 'Tramo' column."""
    if status == "Pagada":
        return "Pagada"
    if days == 0:
        return "Al día"
    if days <= 30:
        return "1-30 días"
    if days <= 60:
        return "31-60 días"
    return "Más de 60 días"


def invoice_clients() -> list[str]:
    """Unique clients in first-appearance order."""
    return list(dict.fromkeys(row[1] for row in INVOICES))


# ---------------------------------------------------------------------------
# Example 02 - Inventory of repetitive tasks
# ---------------------------------------------------------------------------
TIMES_PER_MONTH = {"Diaria": 20, "Semanal": 4, "Mensual": 1}
BIG_TASK_HOURS = 10

TASK_HEADERS = [
    "Área", "Tarea", "Frecuencia", "Minutos por vez", "Personas",
    "¿Reglas claras?", "¿Datos digitales?",
]

TASKS = [
    ("Finanzas", "Conciliar pagos del banco con facturas", "Diaria", 45, 2, "Sí", "Sí"),
    ("Finanzas", "Preparar reporte de cuentas por cobrar", "Semanal", 90, 1, "Sí", "Sí"),
    ("Finanzas", "Revisar gastos de viaje con boletas en papel", "Semanal", 60, 1, "No", "No"),
    ("RR.HH.", "Consolidar horas extra de las sedes", "Mensual", 240, 1, "Sí", "Sí"),
    ("RR.HH.", "Registrar asistencia desde el marcador", "Diaria", 20, 1, "Sí", "Sí"),
    ("RR.HH.", "Evaluar candidatos después de la entrevista", "Semanal", 120, 2, "No", "Sí"),
    ("Operaciones", "Actualizar stock en Excel desde guías en papel", "Diaria", 30, 2, "Sí", "No"),
    ("Operaciones", "Enviar reporte diario de despachos por correo", "Diaria", 25, 1, "Sí", "Sí"),
    ("Operaciones", "Cruzar pedidos de SAP con despachos", "Semanal", 150, 1, "Sí", "Sí"),
    ("Operaciones", "Responder consultas de estado de pedido", "Diaria", 40, 3, "No", "Sí"),
]

AREAS = ["Finanzas", "RR.HH.", "Operaciones"]
PRIORITIES = ["Alta", "Media", "Baja"]


def task_hours(frequency: str, minutes: int, people: int) -> float:
    """Hours per month, rounded to one decimal like the Excel formula."""
    return round(TIMES_PER_MONTH[frequency] * minutes * people / 60, 1)


def task_automatable(clear_rules: str, digital: str) -> str:
    return "Sí" if clear_rules == "Sí" and digital == "Sí" else "Revisar"


def task_priority(automatable: str, hours: float) -> str:
    if automatable != "Sí":
        return "Baja"
    return "Alta" if hours >= BIG_TASK_HOURS else "Media"


def task_score(priority: str, hours: float) -> float:
    """Sort key: priority first, then hours (matches the Excel 'Puntaje')."""
    return {"Alta": 2000, "Media": 1000, "Baja": 0}[priority] + hours


# ---------------------------------------------------------------------------
# Example 03 - Overtime consolidation across offices (RR.HH.)
# ---------------------------------------------------------------------------
OVERTIME_LIMIT = 40

OVERTIME_HEADERS = [
    "Sede", "Mes", "Código empleado", "Área", "Horas extra", "Tarifa por hora (S/)",
]

SITES = ["Lima", "Arequipa", "Trujillo"]
MONTHS = ["2026-10", "2026-11", "2026-12"]

_EMPLOYEES = [
    ("Lima", "E-101", "Ventas", 18.0),
    ("Lima", "E-102", "Soporte", 20.0),
    ("Arequipa", "E-201", "Operaciones", 16.0),
    ("Arequipa", "E-202", "Ventas", 18.0),
    ("Trujillo", "E-301", "Soporte", 20.0),
    ("Trujillo", "E-302", "Operaciones", 16.0),
]

_HOURS = {
    "2026-10": [12, 18, 8, 10, 15, 6],
    "2026-11": [14, 22, 9, 12, 16, 7],
    "2026-12": [16, 45, 11, 13, 18, 9],
}

OVERTIME = [
    (site, month, code, area, _HOURS[month][i], rate)
    for month in MONTHS
    for i, (site, code, area, rate) in enumerate(_EMPLOYEES)
]
# A row pasted twice by mistake, to show the duplicate check working.
OVERTIME.append(("Arequipa", "2026-11", "E-201", "Operaciones", 9, 16.0))


def overtime_validation(rows: list[tuple]) -> list[str]:
    """Validation label per row: duplicates first, then the hours limit."""
    seen: set[tuple] = set()
    labels = []
    for site, month, code, _area, hours, _rate in rows:
        key = (site, month, code)
        if key in seen:
            labels.append("Revisar: duplicado")
        elif hours > OVERTIME_LIMIT:
            labels.append("Revisar: supera el límite")
        else:
            labels.append("OK")
        seen.add(key)
    return labels
