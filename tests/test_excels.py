"""Checks the example workbooks: structure, formulas, charts and results.

Results are verified against the values Excel cached when the files were
generated with ``python -m herramientas.generar_excels --recalc``. Every
expected number is recomputed here in Python from ``datos_ejemplo``, so a
wrong formula in a workbook makes these tests fail.
"""

import zipfile
from pathlib import Path

import pytest
from openpyxl import load_workbook

from herramientas import datos_ejemplo as d
from herramientas.generar_excels import WORKBOOKS

EXCEL_ERRORS = ("#VALUE!", "#N/A", "#REF!", "#DIV/0!", "#NAME?", "#NUM!", "#NULL!")


def values(key):
    return load_workbook(WORKBOOKS[key], data_only=True)


def formulas(key):
    return load_workbook(WORKBOOKS[key])


def row_of(ws, column: str, label, start: int = 1) -> int:
    """First row at or after ``start`` whose cell in ``column`` equals ``label``."""
    for row in range(start, ws.max_row + 1):
        if ws[f"{column}{row}"].value == label:
            return row
    raise AssertionError(f"'{label}' no aparece en la columna {column} de {ws.title}")


def approx(value):
    return pytest.approx(value, abs=0.01)


# ---------------------------------------------------------------------------
# Every workbook
# ---------------------------------------------------------------------------
@pytest.mark.parametrize("key", sorted(WORKBOOKS))
def test_workbook_has_expected_sheets(key):
    wb = values(key)
    assert wb.sheetnames[0] == "Instrucciones"
    assert "Resumen" in wb.sheetnames


@pytest.mark.parametrize("key", sorted(WORKBOOKS))
def test_workbook_has_charts(key):
    with zipfile.ZipFile(WORKBOOKS[key]) as z:
        charts = [n for n in z.namelist() if n.startswith("xl/charts/chart")]
    assert len(charts) >= 2, f"{key}: se esperaban al menos 2 gráficos"


@pytest.mark.parametrize("key", sorted(WORKBOOKS))
def test_workbook_was_recalculated_without_errors(key):
    wb_values, wb_formulas = values(key), formulas(key)
    for ws in wb_formulas.worksheets:
        cached = wb_values[ws.title]
        for row in ws.iter_rows():
            for cell in row:
                if isinstance(cell.value, str) and cell.value.startswith("="):
                    result = cached[cell.coordinate].value
                    assert result is not None, (
                        f"{key}!{ws.title}!{cell.coordinate} no tiene resultado guardado: "
                        "ejecuta `python -m herramientas.generar_excels --recalc` en Windows con Excel"
                    )
                    assert result not in EXCEL_ERRORS, f"{key}!{ws.title}!{cell.coordinate} = {result}"


# ---------------------------------------------------------------------------
# 01 - Accounts receivable
# ---------------------------------------------------------------------------
def test_invoices_row_formulas():
    ws = values("facturas")["Datos"]
    for i, (_inv, _client, _issued, due, _amount, status) in enumerate(d.INVOICES):
        r = 5 + i
        days = d.days_overdue(due, status)
        assert ws[f"G{r}"].value == days, f"fila {r}: días de atraso"
        assert ws[f"H{r}"].value == d.aging_bucket(days, status), f"fila {r}: tramo"


def test_invoices_computed_columns_are_formulas():
    ws = formulas("facturas")["Datos"]
    for r in range(5, 5 + len(d.INVOICES)):
        assert str(ws[f"G{r}"].value).startswith("=IF(")
        assert str(ws[f"H{r}"].value).startswith("=IF(")


def test_invoices_summary():
    ws = values("facturas")["Resumen"]
    pending = [row for row in d.INVOICES if row[5] == "Pendiente"]
    overdue = [row for row in pending if d.days_overdue(row[3], row[5]) > 0]
    total = sum(row[4] for row in d.INVOICES)
    pending_sum = sum(row[4] for row in pending)
    overdue_sum = sum(row[4] for row in overdue)
    assert ws["B5"].value == approx(total)
    assert ws["D5"].value == approx(pending_sum)
    assert ws["F5"].value == approx(overdue_sum)
    assert ws["H5"].value == approx(overdue_sum / pending_sum)

    for client in d.invoice_clients():
        r = row_of(ws, "B", client)
        assert ws[f"C{r}"].value == approx(sum(x[4] for x in pending if x[1] == client)), client
        assert ws[f"D{r}"].value == approx(sum(x[4] for x in overdue if x[1] == client)), client
        assert ws[f"E{r}"].value == sum(1 for x in overdue if x[1] == client), client

    for bucket in d.AGING_BUCKETS:
        r = row_of(ws, "B", bucket)
        rows = [x for x in d.INVOICES if d.aging_bucket(d.days_overdue(x[3], x[5]), x[5]) == bucket]
        assert ws[f"C{r}"].value == approx(sum(x[4] for x in rows)), bucket
        assert ws[f"D{r}"].value == len(rows), bucket


# ---------------------------------------------------------------------------
# 02 - Inventory of repetitive tasks
# ---------------------------------------------------------------------------
def expected_tasks():
    rows = []
    for area, task, freq, minutes, people, rules, digital in d.TASKS:
        hours = d.task_hours(freq, minutes, people)
        automatable = d.task_automatable(rules, digital)
        priority = d.task_priority(automatable, hours)
        rows.append((area, task, hours, automatable, priority, d.task_score(priority, hours)))
    ranked = sorted(rows, key=lambda x: -x[5])
    return rows, ranked


def test_inventory_row_formulas():
    ws = values("inventario")["Inventario"]
    rows, ranked = expected_tasks()
    for i, (_area, task, hours, automatable, priority, _score) in enumerate(rows):
        r = 5 + i
        assert ws[f"B{r}"].value == task
        assert ws[f"I{r}"].value == approx(hours), task
        assert ws[f"J{r}"].value == automatable, task
        assert ws[f"K{r}"].value == priority, task
        assert ws[f"M{r}"].value == ranked.index(rows[i]) + 1, task


def test_inventory_summary_and_top3():
    ws = values("inventario")["Resumen"]
    rows, ranked = expected_tasks()
    assert ws["B5"].value == approx(sum(x[2] for x in rows))
    assert ws["D5"].value == approx(sum(x[2] for x in rows if x[3] == "Sí"))
    assert ws["F5"].value == sum(1 for x in rows if x[4] == "Alta")
    assert ws["H5"].value == approx(sum(x[2] for x in ranked[:3]))

    for area in d.AREAS:
        r = row_of(ws, "B", area)
        assert ws[f"C{r}"].value == approx(sum(x[2] for x in rows if x[0] == area)), area
        assert ws[f"D{r}"].value == approx(sum(x[2] for x in rows if x[0] == area and x[3] == "Sí")), area

    for priority in d.PRIORITIES:
        r = row_of(ws, "B", priority)
        assert ws[f"C{r}"].value == sum(1 for x in rows if x[4] == priority), priority

    header = row_of(ws, "B", "Orden")
    for i in range(3):
        r = header + 1 + i
        assert ws[f"C{r}"].value == ranked[i][1]
        assert ws[f"F{r}"].value == approx(ranked[i][2])


# ---------------------------------------------------------------------------
# 03 - Overtime consolidation
# ---------------------------------------------------------------------------
def test_overtime_validation_column():
    ws = values("horas_extra")["Consolidado"]
    labels = d.overtime_validation(d.OVERTIME)
    for i, (row, label) in enumerate(zip(d.OVERTIME, labels)):
        r = 5 + i
        assert ws[f"G{r}"].value == approx(row[4] * row[5]), f"fila {r}: monto"
        assert ws[f"H{r}"].value == label, f"fila {r}: validación"
    assert labels.count("Revisar: duplicado") == 1
    assert labels.count("Revisar: supera el límite") == 1


def test_overtime_summary_excludes_duplicates():
    ws = values("horas_extra")["Resumen"]
    labels = d.overtime_validation(d.OVERTIME)
    valid = [row for row, label in zip(d.OVERTIME, labels) if label != "Revisar: duplicado"]
    assert ws["B5"].value == approx(sum(x[4] for x in valid))
    assert ws["D5"].value == approx(sum(x[4] * x[5] for x in valid))
    assert ws["F5"].value == sum(1 for label in labels if label.startswith("Revisar"))
    assert ws["H5"].value == labels.count("Revisar: supera el límite")

    header = row_of(ws, "B", "Mes")
    sites = [ws.cell(row=header, column=3 + j).value for j in range(len(d.SITES))]
    assert sites == d.SITES
    for month in d.MONTHS:
        r = row_of(ws, "B", month, start=header)
        for j, site in enumerate(d.SITES):
            expected = sum(x[4] for x in valid if x[0] == site and x[1] == month)
            assert ws.cell(row=r, column=3 + j).value == approx(expected), (month, site)

    site_header = row_of(ws, "B", "Sede")
    for site in d.SITES:
        r = row_of(ws, "B", site, start=site_header)
        expected = sum(x[4] * x[5] for x in valid if x[0] == site)
        assert ws[f"C{r}"].value == approx(expected), site


# ---------------------------------------------------------------------------
# Sample data rules (pure Python)
# ---------------------------------------------------------------------------
def test_sample_data_rules():
    assert d.days_overdue(d.CUTOFF_DATE, "Pendiente") == 0
    assert d.aging_bucket(30, "Pendiente") == "1-30 días"
    assert d.aging_bucket(31, "Pendiente") == "31-60 días"
    assert d.aging_bucket(61, "Pendiente") == "Más de 60 días"
    assert d.task_priority("Sí", d.BIG_TASK_HOURS) == "Alta"
    assert d.task_priority("Revisar", 999) == "Baja"
