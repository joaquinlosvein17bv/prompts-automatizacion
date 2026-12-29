"""Build the example Excel workbooks for the prompt library.

Usage (from the repository root):

    python -m herramientas.generar_excels             # build with openpyxl
    python -m herramientas.generar_excels --recalc    # build + recalculate in Excel (Windows)
    python -m herramientas.generar_excels --recalc --previews   # also export PNG previews

openpyxl writes formulas but never calculates them. ``--recalc`` opens each
file in Microsoft Excel (COM automation), recalculates and saves, so the
cached results are stored in the file and the tests can verify them on any
machine, including CI without Excel.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from openpyxl import Workbook
from openpyxl.chart import BarChart, LineChart, PieChart, Reference
from openpyxl.chart.label import DataLabelList
from openpyxl.chart.series import DataPoint
from openpyxl.comments import Comment
from openpyxl.formatting.rule import CellIsRule, DataBarRule, FormulaRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.worksheet.table import Table, TableStyleInfo

from herramientas import datos_ejemplo as d

ROOT = Path(__file__).resolve().parent.parent
EXAMPLES = ROOT / "ejemplos"

WORKBOOKS = {
    "facturas": EXAMPLES / "01-facturas-por-cobrar" / "facturas-por-cobrar.xlsx",
    "inventario": EXAMPLES / "02-inventario-tareas" / "inventario-tareas.xlsx",
    "horas_extra": EXAMPLES / "03-horas-extra-sedes" / "horas-extra-sedes.xlsx",
}

# ---------------------------------------------------------------------------
# Visual style
# ---------------------------------------------------------------------------
NAVY = "1F3864"
BLUE = "2E75B6"
TEAL = "00A3A1"
ORANGE = "F4B183"
LIGHT = "EEF3FA"
GREY_TEXT = "595959"
INPUT_FILL = "FFF2CC"
SERIES_COLORS = [BLUE, TEAL, "ED7D31", "A5A5A5", "FFC000", "70AD47"]

# Summary formulas read this many rows so pasted rows are counted too.
RANGE_END = 500

MONEY = '"S/ "#,##0.00'
DATE = "dd/mm/yyyy"
THIN = Side(style="thin", color="BFBFBF")
BOX = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)

def solid(color: str) -> PatternFill:
    # Conditional formats read the background color, normal cells the
    # foreground one: set both so the same fill works in either place.
    return PatternFill("solid", start_color=color, end_color=color)


GOOD = (solid("C6EFCE"), Font(color="006100", bold=True))
WARN = (solid("FFEB9C"), Font(color="9C5700", bold=True))
ALERT = (solid("FCE4D6"), Font(color="C65911", bold=True))
BAD = (solid("FFC7CE"), Font(color="9C0006", bold=True))
MUTED = (solid("EDEDED"), Font(color="7F7F7F"))


def title_block(ws, title: str, subtitle: str, last_col: int) -> None:
    """Navy banner in row 1 and a grey subtitle in row 2."""
    end = get_column_letter(last_col)
    ws.merge_cells(f"A1:{end}1")
    ws.merge_cells(f"A2:{end}2")
    ws["A1"] = title
    ws["A1"].font = Font(size=18, bold=True, color="FFFFFF")
    ws["A1"].fill = PatternFill("solid", fgColor=NAVY)
    ws["A1"].alignment = Alignment(vertical="center", indent=1)
    ws["A2"] = subtitle
    ws["A2"].font = Font(size=10, italic=True, color=GREY_TEXT)
    ws["A2"].alignment = Alignment(vertical="center", indent=1)
    ws.row_dimensions[1].height = 34
    ws.row_dimensions[2].height = 20
    ws.sheet_view.showGridLines = False


def widths(ws, values: dict[str, float]) -> None:
    for col, width in values.items():
        ws.column_dimensions[col].width = width


def header_row(ws, row: int, first_col: int, labels: list[str]) -> None:
    for offset, label in enumerate(labels):
        cell = ws.cell(row=row, column=first_col + offset, value=label)
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = PatternFill("solid", fgColor=BLUE)
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        cell.border = BOX
    ws.row_dimensions[row].height = 30


def section_label(ws, cell: str, text: str) -> None:
    ws[cell] = text
    ws[cell].font = Font(size=12, bold=True, color=NAVY)


def body_cell(cell, number_format: str | None = None, bold: bool = False) -> None:
    cell.border = BOX
    if number_format:
        cell.number_format = number_format
    if bold:
        cell.font = Font(bold=True)
        cell.fill = PatternFill("solid", fgColor=LIGHT)


def kpi_card(ws, top_left: str, label: str, formula: str, number_format: str) -> None:
    """Two-row card: small label on top, big value below (2 columns wide)."""
    col = ws[top_left].column
    row = ws[top_left].row
    first, second = get_column_letter(col), get_column_letter(col + 1)
    ws.merge_cells(f"{first}{row}:{second}{row}")
    ws.merge_cells(f"{first}{row + 1}:{second}{row + 1}")
    label_cell = ws[f"{first}{row}"]
    value_cell = ws[f"{first}{row + 1}"]
    label_cell.value = label
    label_cell.font = Font(size=9, bold=True, color="FFFFFF")
    label_cell.fill = PatternFill("solid", fgColor=BLUE)
    label_cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    value_cell.value = formula
    value_cell.number_format = number_format
    value_cell.font = Font(size=18, bold=True, color=NAVY)
    value_cell.fill = PatternFill("solid", fgColor=LIGHT)
    value_cell.alignment = Alignment(horizontal="center", vertical="center")
    for r in (row, row + 1):
        for c in (first, second):
            ws[f"{c}{r}"].border = BOX
    ws.row_dimensions[row].height = 30
    ws.row_dimensions[row + 1].height = 38


def add_table(ws, name: str, ref: str) -> None:
    table = Table(displayName=name, ref=ref)
    table.tableStyleInfo = TableStyleInfo(
        name="TableStyleMedium2", showRowStripes=True, showColumnStripes=False
    )
    ws.add_table(table)


def text_rule(ws, ref: str, first_cell: str, text: str, style: tuple) -> None:
    fill, font = style
    ws.conditional_formatting.add(
        ref, FormulaRule(formula=[f'{first_cell}="{text}"'], fill=fill, font=font)
    )


def style_axes(chart, legend: str | None = "r") -> None:
    # Recent Excel builds hide axes written by openpyxl unless delete=False.
    chart.x_axis.delete = False
    chart.y_axis.delete = False
    chart.y_axis.number_format = "#,##0"
    chart.y_axis.title = None
    if legend is None:
        chart.legend = None
    else:
        chart.legend.position = legend
        chart.legend.overlay = False
    if chart.title is not None:
        chart.title.overlay = False


def value_labels(number_format: str) -> DataLabelList:
    """Show only the value on each bar (no series/category name or key)."""
    labels = DataLabelList()
    labels.showVal = True
    labels.showSerName = False
    labels.showCatName = False
    labels.showLegendKey = False
    labels.showPercent = False
    labels.numFmt = number_format
    return labels


def color_series(chart) -> None:
    for i, series in enumerate(chart.series):
        color = SERIES_COLORS[i % len(SERIES_COLORS)]
        series.graphicalProperties.solidFill = color
        series.graphicalProperties.line.solidFill = color


def bar_chart(title: str, data: Reference, cats: Reference, label_format: str,
              legend: str | None = "r") -> BarChart:
    chart = BarChart()
    chart.type = "col"
    chart.grouping = "clustered"
    chart.title = title
    chart.y_axis.majorGridlines = None
    chart.add_data(data, titles_from_data=True)
    chart.set_categories(cats)
    chart.gapWidth = 60
    chart.dataLabels = value_labels(label_format)
    chart.width, chart.height = 18, 9
    color_series(chart)
    style_axes(chart, legend)
    return chart


def pie_chart(title: str, data: Reference, cats: Reference, colors: list[str]) -> PieChart:
    chart = PieChart()
    chart.title = title
    chart.add_data(data, titles_from_data=True)
    chart.set_categories(cats)
    chart.dataLabels = DataLabelList()
    chart.dataLabels.showPercent = True
    chart.dataLabels.showVal = False
    chart.dataLabels.showCatName = False
    chart.dataLabels.showSerName = False
    chart.dataLabels.showLegendKey = False
    chart.dataLabels.showLeaderLines = False
    series = chart.series[0]
    for idx, color in enumerate(colors):
        point = DataPoint(idx=idx)
        point.graphicalProperties.solidFill = color
        point.graphicalProperties.line.solidFill = "FFFFFF"
        series.dPt.append(point)
    chart.legend.position = "r"
    chart.legend.overlay = False
    chart.title.overlay = False
    chart.width, chart.height = 14, 9
    return chart


def landscape_fit(ws, print_area: str) -> None:
    ws.page_setup.orientation = "landscape"
    ws.page_setup.paperSize = ws.PAPERSIZE_A4
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.page_setup.fitToWidth = 1
    ws.page_setup.fitToHeight = 1
    ws.print_area = print_area
    ws.page_margins.left = ws.page_margins.right = 0.4
    ws.page_margins.top = ws.page_margins.bottom = 0.5


def instructions_sheet(wb: Workbook, title: str, purpose: str, steps: list[str], legend: list[tuple]) -> None:
    ws = wb.create_sheet("Instrucciones", 0)
    title_block(ws, title, "Ejemplo con datos ficticios · Biblioteca de prompts para automatización", 8)
    widths(ws, {"A": 4, "B": 30, "C": 18, "D": 18, "E": 18, "F": 18, "G": 18, "H": 18})
    section_label(ws, "B4", "Para qué sirve")
    ws.merge_cells("B5:H5")
    ws["B5"] = purpose
    ws["B5"].alignment = Alignment(wrap_text=True, vertical="top")
    ws.row_dimensions[5].height = 48
    section_label(ws, "B7", "Cómo usarlo")
    row = 8
    for i, step in enumerate(steps, start=1):
        label = ws.cell(row=row, column=2, value=f"Paso {i}")
        label.font = Font(bold=True, color=BLUE)
        label.alignment = Alignment(vertical="top")
        ws.merge_cells(start_row=row, start_column=3, end_row=row, end_column=8)
        ws.cell(row=row, column=3, value=step).alignment = Alignment(wrap_text=True, vertical="top")
        ws.row_dimensions[row].height = 32
        row += 1
    row += 1
    section_label(ws, f"B{row}", "Colores")
    row += 1
    for label, meaning, (fill, font) in legend:
        cell = ws.cell(row=row, column=2, value=label)
        cell.fill, cell.font, cell.border = fill, font, BOX
        ws.merge_cells(start_row=row, start_column=3, end_row=row, end_column=8)
        ws.cell(row=row, column=3, value=meaning)
        row += 1
    landscape_fit(ws, f"A1:H{row}")


# ---------------------------------------------------------------------------
# Workbook 01 - Accounts receivable
# ---------------------------------------------------------------------------
def build_invoices(path: Path) -> None:
    wb = Workbook()
    data = wb.active
    data.title = "Datos"
    n = len(d.INVOICES)
    first, last = 5, 4 + n
    title_block(data, "Facturas por cobrar", "Pega aquí el reporte exportado de SAP (columnas A a F). Las columnas G y H se calculan solas.", 8)
    data["A3"] = "Fecha de corte"
    data["A3"].font = Font(bold=True)
    data["B3"] = d.CUTOFF_DATE
    data["B3"].number_format = DATE
    data["B3"].fill = PatternFill("solid", fgColor=INPUT_FILL)
    data["B3"].border = BOX
    data["B3"].comment = Comment("Cambia esta fecha por el día del reporte (puedes usar =HOY()).", "Plantilla")
    headers = d.INVOICE_HEADERS + ["Días de atraso", "Tramo"]
    header_row(data, 4, 1, headers)
    for i, row in enumerate(d.INVOICES):
        r = first + i
        for c, value in enumerate(row, start=1):
            cell = data.cell(row=r, column=c, value=value)
            cell.border = BOX
        data.cell(row=r, column=3).number_format = DATE
        data.cell(row=r, column=4).number_format = DATE
        data.cell(row=r, column=5).number_format = MONEY
        data.cell(row=r, column=7, value=f'=IF(F{r}="Pendiente",MAX(0,$B$3-D{r}),0)').border = BOX
        data.cell(row=r, column=8, value=(
            f'=IF(F{r}="Pagada","Pagada",IF(G{r}=0,"Al día",IF(G{r}<=30,"1-30 días",'
            f'IF(G{r}<=60,"31-60 días","Más de 60 días"))))'
        )).border = BOX
        data.cell(row=r, column=7).alignment = Alignment(horizontal="center")
        data.cell(row=r, column=8).alignment = Alignment(horizontal="center")
    add_table(data, "Facturas", f"A4:H{last}")
    status = DataValidation(type="list", formula1='"Pendiente,Pagada"', allow_blank=False)
    data.add_data_validation(status)
    status.add(f"F{first}:F{last}")
    tramo = f"H{first}:H{last}"
    text_rule(data, tramo, f"$H{first}", "Más de 60 días", BAD)
    text_rule(data, tramo, f"$H{first}", "31-60 días", ALERT)
    text_rule(data, tramo, f"$H{first}", "1-30 días", WARN)
    text_rule(data, tramo, f"$H{first}", "Al día", GOOD)
    text_rule(data, tramo, f"$H{first}", "Pagada", MUTED)
    widths(data, {"A": 15, "B": 26, "C": 15, "D": 17, "E": 15, "F": 12, "G": 12, "H": 16})
    data.freeze_panes = "A5"
    landscape_fit(data, f"A1:H{last}")

    rng = lambda col: f"Datos!${col}${first}:${col}${RANGE_END}"  # noqa: E731
    res = wb.create_sheet("Resumen")
    title_block(res, "Resumen de cobranza", "Todo se calcula a partir de la hoja Datos. No escribas encima de las fórmulas.", 13)
    widths(res, {"A": 2, "B": 26, "C": 16, "D": 16, "E": 16, "F": 16, "G": 16, "H": 16, "I": 16})
    kpi_card(res, "B4", "Total facturado", f"=SUM({rng('E')})", MONEY)
    kpi_card(res, "D4", "Pendiente de cobro", f'=SUMIFS({rng("E")},{rng("F")},"Pendiente")', MONEY)
    kpi_card(res, "F4", "Monto vencido", f'=SUMIFS({rng("E")},{rng("F")},"Pendiente",{rng("G")},">0")', MONEY)
    kpi_card(res, "H4", "% vencido del pendiente", "=IFERROR(F5/D5,0)", "0.0%")

    section_label(res, "B8", "Por cliente")
    header_row(res, 9, 2, ["Cliente", "Pendiente (S/)", "Vencido (S/)", "Facturas vencidas"])
    clients = d.invoice_clients()
    for i, client in enumerate(clients):
        r = 10 + i
        res.cell(row=r, column=2, value=client)
        res.cell(row=r, column=3, value=f'=SUMIFS({rng("E")},{rng("B")},$B{r},{rng("F")},"Pendiente")')
        res.cell(row=r, column=4, value=f'=SUMIFS({rng("E")},{rng("B")},$B{r},{rng("F")},"Pendiente",{rng("G")},">0")')
        res.cell(row=r, column=5, value=f'=COUNTIFS({rng("B")},$B{r},{rng("F")},"Pendiente",{rng("G")},">0")')
        for c, fmt in ((2, None), (3, MONEY), (4, MONEY), (5, "0")):
            body_cell(res.cell(row=r, column=c), fmt)
    total = 10 + len(clients)
    res.cell(row=total, column=2, value="Total")
    for c, col in ((3, "C"), (4, "D"), (5, "E")):
        res.cell(row=total, column=c, value=f"=SUM({col}10:{col}{total - 1})")
    for c, fmt in ((2, None), (3, MONEY), (4, MONEY), (5, "0")):
        body_cell(res.cell(row=total, column=c), fmt, bold=True)

    aging_top = total + 3
    section_label(res, f"B{aging_top - 1}", "Por antigüedad de la deuda")
    header_row(res, aging_top, 2, ["Tramo", "Monto (S/)", "Facturas"])
    for i, bucket in enumerate(d.AGING_BUCKETS):
        r = aging_top + 1 + i
        res.cell(row=r, column=2, value=bucket)
        res.cell(row=r, column=3, value=f"=SUMIFS({rng('E')},{rng('H')},$B{r})")
        res.cell(row=r, column=4, value=f"=COUNTIFS({rng('H')},$B{r})")
        for c, fmt in ((2, None), (3, MONEY), (4, "0")):
            body_cell(res.cell(row=r, column=c), fmt)
    aging_last = aging_top + len(d.AGING_BUCKETS)

    bar = bar_chart(
        "Pendiente vs. vencido por cliente",
        Reference(res, min_col=3, max_col=4, min_row=9, max_row=total - 1),
        Reference(res, min_col=2, min_row=10, max_row=total - 1), "#,##0",
    )
    res.add_chart(bar, "G8")
    pie = pie_chart(
        "Deuda pendiente por antigüedad",
        Reference(res, min_col=3, min_row=aging_top, max_row=aging_last),
        Reference(res, min_col=2, min_row=aging_top + 1, max_row=aging_last),
        ["70AD47", "FFC000", "ED7D31", "C00000"],
    )
    res.add_chart(pie, f"B{aging_last + 3}")
    landscape_fit(res, f"A1:Q{aging_last + 21}")

    instructions_sheet(
        wb, "Facturas por cobrar · Cómo usar este archivo",
        "Reemplaza el control manual de facturas vencidas: calcula los días de atraso, "
        "clasifica cada factura por antigüedad y arma el resumen por cliente con gráficos, "
        "listo para enviar por correo.",
        [
            "Exporta las facturas de SAP y pega las columnas A a F en la hoja Datos, debajo de los títulos. Si hay más filas que antes, copia las fórmulas de G y H hasta la última fila (doble clic en el cuadrito de la esquina de la celda).",
            "Cambia la Fecha de corte (celda amarilla B3) por la fecha del reporte.",
            "Revisa la hoja Resumen: los totales y gráficos se actualizan solos.",
            "Si aparece un cliente nuevo, agrégalo en la columna B de la tabla Por cliente y copia las fórmulas de la fila de arriba.",
            "Antes de enviar, revisa a mano las facturas en rojo (más de 60 días): esas necesitan una llamada.",
        ],
        [
            ("Más de 60 días", "Llamar al cliente hoy.", BAD),
            ("31-60 días", "Enviar recordatorio formal.", ALERT),
            ("1-30 días", "Seguimiento normal.", WARN),
            ("Al día", "Todavía no vence.", GOOD),
        ],
    )
    wb.active = wb.sheetnames.index("Resumen")
    path.parent.mkdir(parents=True, exist_ok=True)
    wb.save(path)


# ---------------------------------------------------------------------------
# Workbook 02 - Inventory of repetitive tasks
# ---------------------------------------------------------------------------
def build_inventory(path: Path) -> None:
    wb = Workbook()
    params = wb.active
    params.title = "Parámetros"
    title_block(params, "Parámetros", "Valores que usan las fórmulas del inventario. Puedes ajustarlos.", 4)
    widths(params, {"A": 44, "B": 16, "C": 4, "D": 4})
    header_row(params, 4, 1, ["Frecuencia", "Veces al mes"])
    for i, (freq, times) in enumerate(d.TIMES_PER_MONTH.items()):
        r = 5 + i
        params.cell(row=r, column=1, value=freq).border = BOX
        cell = params.cell(row=r, column=2, value=times)
        cell.border, cell.fill = BOX, PatternFill("solid", fgColor=INPUT_FILL)
    header_row(params, 9, 1, ["Parámetro", "Valor"])
    params["A10"] = "Horas al mes para considerar una tarea grande"
    params["A10"].border = BOX
    params["B10"] = d.BIG_TASK_HOURS
    params["B10"].border, params["B10"].fill = BOX, PatternFill("solid", fgColor=INPUT_FILL)

    inv = wb.create_sheet("Inventario")
    n = len(d.TASKS)
    first, last = 5, 4 + n
    title_block(inv, "Inventario de tareas repetitivas", "Completa las columnas A a G. De la H a la M se calculan solas.", 13)
    headers = d.TASK_HEADERS + ["Veces al mes", "Horas al mes", "Automatizable", "Prioridad", "Puntaje", "Orden"]
    header_row(inv, 4, 1, headers)
    for i, row in enumerate(d.TASKS):
        r = first + i
        for c, value in enumerate(row, start=1):
            inv.cell(row=r, column=c, value=value).border = BOX
        formulas = {
            8: f"=INDEX(Parámetros!$B$5:$B$7,MATCH(C{r},Parámetros!$A$5:$A$7,0))",
            9: f"=ROUND(H{r}*D{r}*E{r}/60,1)",
            10: f'=IF(AND(F{r}="Sí",G{r}="Sí"),"Sí","Revisar")',
            11: f'=IF(J{r}="Sí",IF(I{r}>=Parámetros!$B$10,"Alta","Media"),"Baja")',
            12: f'=IF(K{r}="Alta",2000,IF(K{r}="Media",1000,0))+I{r}',
            13: f"=RANK(L{r},$L${first}:$L${RANGE_END},0)",
        }
        for c, formula in formulas.items():
            cell = inv.cell(row=r, column=c, value=formula)
            cell.border = BOX
            cell.alignment = Alignment(horizontal="center")
        inv.cell(row=r, column=9).number_format = "0.0"
        inv.cell(row=r, column=12).number_format = "0.0"
        for c in (3, 4, 5, 6, 7):
            inv.cell(row=r, column=c).alignment = Alignment(horizontal="center")
    add_table(inv, "Inventario", f"A4:M{last}")
    freq = DataValidation(type="list", formula1='"Diaria,Semanal,Mensual"')
    yes_no = DataValidation(type="list", formula1='"Sí,No"')
    inv.add_data_validation(freq)
    inv.add_data_validation(yes_no)
    freq.add(f"C{first}:C{last}")
    yes_no.add(f"F{first}:G{last}")
    inv.conditional_formatting.add(
        f"I{first}:I{last}", DataBarRule(start_type="num", start_value=0, end_type="max", color=BLUE)
    )
    prio = f"K{first}:K{last}"
    text_rule(inv, prio, f"$K{first}", "Alta", BAD)
    text_rule(inv, prio, f"$K{first}", "Media", WARN)
    text_rule(inv, prio, f"$K{first}", "Baja", MUTED)
    text_rule(inv, f"J{first}:J{last}", f"$J{first}", "Sí", GOOD)
    widths(inv, {"A": 13, "B": 46, "C": 12, "D": 11, "E": 10, "F": 11, "G": 11,
                 "H": 10, "I": 16, "J": 14, "K": 11, "L": 10, "M": 9})
    inv.freeze_panes = "C5"
    landscape_fit(inv, f"A1:M{last}")

    rng = lambda col: f"Inventario!${col}${first}:${col}${RANGE_END}"  # noqa: E731
    res = wb.create_sheet("Resumen")
    title_block(res, "Dónde se van las horas del equipo", "Resumen automático del inventario: qué automatizar primero.", 13)
    widths(res, {"A": 2, "B": 18, "C": 16, "D": 16, "E": 16, "F": 16, "G": 4, "H": 16, "I": 16})
    kpi_card(res, "B4", "Horas manuales al mes", f"=SUM({rng('I')})", "0.0")
    kpi_card(res, "D4", "Horas automatizables", f'=SUMIFS({rng("I")},{rng("J")},"Sí")', "0.0")
    kpi_card(res, "F4", "Tareas con prioridad Alta", f'=COUNTIFS({rng("K")},"Alta")', "0")
    kpi_card(res, "H4", "Horas del Top 3", f'=SUMIFS({rng("I")},{rng("M")},"<=3")', "0.0")

    section_label(res, "B8", "Por área")
    header_row(res, 9, 2, ["Área", "Horas al mes", "Automatizables"])
    for i, area in enumerate(d.AREAS):
        r = 10 + i
        res.cell(row=r, column=2, value=area)
        res.cell(row=r, column=3, value=f"=SUMIFS({rng('I')},{rng('A')},$B{r})")
        res.cell(row=r, column=4, value=f'=SUMIFS({rng("I")},{rng("A")},$B{r},{rng("J")},"Sí")')
        for c, fmt in ((2, None), (3, "0.0"), (4, "0.0")):
            body_cell(res.cell(row=r, column=c), fmt)
    area_total = 10 + len(d.AREAS)
    res.cell(row=area_total, column=2, value="Total")
    res.cell(row=area_total, column=3, value=f"=SUM(C10:C{area_total - 1})")
    res.cell(row=area_total, column=4, value=f"=SUM(D10:D{area_total - 1})")
    for c, fmt in ((2, None), (3, "0.0"), (4, "0.0")):
        body_cell(res.cell(row=area_total, column=c), fmt, bold=True)

    prio_top = area_total + 3
    section_label(res, f"B{prio_top - 1}", "Por prioridad")
    header_row(res, prio_top, 2, ["Prioridad", "Tareas", "Horas al mes"])
    for i, p in enumerate(d.PRIORITIES):
        r = prio_top + 1 + i
        res.cell(row=r, column=2, value=p)
        res.cell(row=r, column=3, value=f"=COUNTIFS({rng('K')},$B{r})")
        res.cell(row=r, column=4, value=f"=SUMIFS({rng('I')},{rng('K')},$B{r})")
        for c, fmt in ((2, None), (3, "0"), (4, "0.0")):
            body_cell(res.cell(row=r, column=c), fmt)
    prio_last = prio_top + len(d.PRIORITIES)

    top_header = prio_last + 3
    section_label(res, f"B{top_header - 1}", "Top 3 a automatizar")
    header_row(res, top_header, 2, ["Orden", "Tarea", "", "", "Horas al mes"])
    res.merge_cells(start_row=top_header, start_column=3, end_row=top_header, end_column=5)
    for i in range(3):
        r = top_header + 1 + i
        res.cell(row=r, column=2, value=i + 1)
        res.cell(row=r, column=3, value=f"=INDEX({rng('B')},MATCH($B{r},{rng('M')},0))")
        res.cell(row=r, column=6, value=f"=INDEX({rng('I')},MATCH($B{r},{rng('M')},0))")
        for c, fmt in ((2, "0"), (3, None), (4, None), (5, None), (6, "0.0")):
            body_cell(res.cell(row=r, column=c), fmt)
        res.merge_cells(start_row=r, start_column=3, end_row=r, end_column=5)
        res.cell(row=r, column=2).alignment = Alignment(horizontal="center")
    top_last = top_header + 3

    bar = bar_chart(
        "Horas al mes por área",
        Reference(res, min_col=3, max_col=4, min_row=9, max_row=area_total - 1),
        Reference(res, min_col=2, min_row=10, max_row=area_total - 1), "0.0",
    )
    res.add_chart(bar, "H8")
    pie = pie_chart(
        "Tareas por prioridad",
        Reference(res, min_col=3, min_row=prio_top, max_row=prio_last),
        Reference(res, min_col=2, min_row=prio_top + 1, max_row=prio_last),
        ["C00000", "FFC000", "A5A5A5"],
    )
    res.add_chart(pie, f"B{top_last + 3}")
    landscape_fit(res, f"A1:Q{top_last + 21}")

    instructions_sheet(
        wb, "Inventario de tareas · Cómo usar este archivo",
        "Te dice con números qué tareas manuales conviene automatizar primero: calcula las horas "
        "al mes de cada tarea, marca si sigue reglas claras y asigna una prioridad.",
        [
            "En la hoja Inventario, escribe una fila por tarea (columnas A a G) usando las listas desplegables. En filas nuevas, copia las fórmulas de H a M desde la fila de arriba.",
            "Si tu equipo trabaja otra cantidad de días, ajusta las veces al mes en la hoja Parámetros.",
            "Ajusta el umbral de 'tarea grande' en Parámetros (celda B10).",
            "Mira la hoja Resumen: el Top 3 sale ordenado por prioridad y luego por horas.",
            "Valida el inventario con el equipo antes de decidir: los minutos son estimaciones.",
        ],
        [
            ("Alta", "Automatizable y supera el umbral de horas: empezar por aquí.", BAD),
            ("Media", "Automatizable, pero ahorra menos horas.", WARN),
            ("Baja", "Necesita criterio humano o datos en papel: revisar primero el proceso.", MUTED),
        ],
    )
    wb.active = wb.sheetnames.index("Resumen")
    path.parent.mkdir(parents=True, exist_ok=True)
    wb.save(path)


# ---------------------------------------------------------------------------
# Workbook 03 - Overtime consolidation
# ---------------------------------------------------------------------------
def build_overtime(path: Path) -> None:
    wb = Workbook()
    params = wb.active
    params.title = "Parámetros"
    title_block(params, "Parámetros", "Reglas del negocio que usan las validaciones.", 3)
    widths(params, {"A": 40, "B": 14, "C": 4})
    header_row(params, 3, 1, ["Regla", "Valor"])
    params["A4"] = "Límite de horas extra al mes por persona"
    params["A4"].border = BOX
    params["B4"] = d.OVERTIME_LIMIT
    params["B4"].border, params["B4"].fill = BOX, PatternFill("solid", fgColor=INPUT_FILL)

    con = wb.create_sheet("Consolidado")
    n = len(d.OVERTIME)
    first, last = 5, 4 + n
    title_block(con, "Horas extra consolidadas", "Una sola tabla con los reportes de las 3 sedes (en la versión final la llena Power Query).", 8)
    header_row(con, 4, 1, d.OVERTIME_HEADERS + ["Monto (S/)", "Validación"])
    for i, row in enumerate(d.OVERTIME):
        r = first + i
        for c, value in enumerate(row, start=1):
            con.cell(row=r, column=c, value=value).border = BOX
        con.cell(row=r, column=6).number_format = MONEY
        con.cell(row=r, column=7, value=f"=E{r}*F{r}").number_format = MONEY
        con.cell(row=r, column=8, value=(
            f'=IF(COUNTIFS($A${first}:A{r},A{r},$B${first}:B{r},B{r},$C${first}:C{r},C{r})>1,'
            f'"Revisar: duplicado",IF(E{r}>Parámetros!$B$4,"Revisar: supera el límite","OK"))'
        ))
        for c in (7, 8):
            con.cell(row=r, column=c).border = BOX
        for c in (1, 2, 3, 5, 8):
            con.cell(row=r, column=c).alignment = Alignment(horizontal="center")
    add_table(con, "HorasExtra", f"A4:H{last}")
    val = f"H{first}:H{last}"
    con.conditional_formatting.add(val, FormulaRule(formula=[f'LEFT($H{first},7)="Revisar"'], fill=BAD[0], font=BAD[1]))
    text_rule(con, val, f"$H{first}", "OK", GOOD)
    con.conditional_formatting.add(
        f"E{first}:E{last}",
        CellIsRule(operator="greaterThan", formula=["Parámetros!$B$4"], font=Font(color="9C0006", bold=True)),
    )
    widths(con, {"A": 12, "B": 11, "C": 15, "D": 14, "E": 12, "F": 15, "G": 14, "H": 26})
    con.freeze_panes = "A5"
    landscape_fit(con, f"A1:H{last}")

    rng = lambda col: f"Consolidado!${col}${first}:${col}${RANGE_END}"  # noqa: E731
    not_dup = f'{rng("H")},"<>Revisar: duplicado"'
    res = wb.create_sheet("Resumen")
    title_block(res, "Horas extra por sede y mes", "Los duplicados no se suman; las filas a revisar se cuentan aparte.", 13)
    widths(res, {"A": 2, "B": 16, "C": 14, "D": 14, "E": 14, "F": 14, "G": 4, "H": 16, "I": 16})
    kpi_card(res, "B4", "Horas extra válidas", f"=SUMIFS({rng('E')},{not_dup})", "0")
    kpi_card(res, "D4", "Monto a pagar", f"=SUMIFS({rng('G')},{not_dup})", MONEY)
    kpi_card(res, "F4", "Filas a revisar", f'=COUNTIF({rng("H")},"Revisar*")', "0")
    kpi_card(res, "H4", "Sobre el límite", f'=COUNTIFS({rng("H")},"Revisar: supera el límite")', "0")

    section_label(res, "B8", "Horas por sede y mes")
    header_row(res, 9, 2, ["Mes"] + d.SITES + ["Total"])
    for i, month in enumerate(d.MONTHS):
        r = 10 + i
        res.cell(row=r, column=2, value=month)
        body_cell(res.cell(row=r, column=2))
        for j in range(len(d.SITES)):
            col = get_column_letter(3 + j)
            res.cell(row=r, column=3 + j, value=f"=SUMIFS({rng('E')},{rng('A')},{col}$9,{rng('B')},$B{r},{not_dup})")
            body_cell(res.cell(row=r, column=3 + j), "0")
        res.cell(row=r, column=6, value=f"=SUM(C{r}:E{r})")
        body_cell(res.cell(row=r, column=6), "0", bold=True)
    month_total = 10 + len(d.MONTHS)
    res.cell(row=month_total, column=2, value="Total")
    for c in range(3, 7):
        col = get_column_letter(c)
        res.cell(row=month_total, column=c, value=f"=SUM({col}10:{col}{month_total - 1})")
    for c in range(2, 7):
        body_cell(res.cell(row=month_total, column=c), "0" if c > 2 else None, bold=True)

    site_top = month_total + 3
    section_label(res, f"B{site_top - 1}", "Monto por sede")
    header_row(res, site_top, 2, ["Sede", "Monto (S/)"])
    for i, site in enumerate(d.SITES):
        r = site_top + 1 + i
        res.cell(row=r, column=2, value=site)
        res.cell(row=r, column=3, value=f"=SUMIFS({rng('G')},{rng('A')},$B{r},{not_dup})")
        body_cell(res.cell(row=r, column=2))
        body_cell(res.cell(row=r, column=3), MONEY)
    site_last = site_top + len(d.SITES)

    line = LineChart()
    line.title = "Tendencia de horas extra por sede"
    line.add_data(Reference(res, min_col=3, max_col=5, min_row=9, max_row=month_total - 1), titles_from_data=True)
    line.set_categories(Reference(res, min_col=2, min_row=10, max_row=month_total - 1))
    for i, series in enumerate(line.series):
        color = SERIES_COLORS[i]
        series.graphicalProperties.line.solidFill = color
        series.graphicalProperties.line.width = 32000
        series.marker.symbol = "circle"
        series.marker.size = 8
        series.marker.graphicalProperties.solidFill = color
        series.marker.graphicalProperties.line.solidFill = color
        series.smooth = False
    line.width, line.height = 18, 9
    style_axes(line)
    res.add_chart(line, "H8")
    bar = bar_chart(
        "Monto a pagar por sede",
        Reference(res, min_col=3, min_row=site_top, max_row=site_last),
        Reference(res, min_col=2, min_row=site_top + 1, max_row=site_last), "#,##0", legend=None,
    )
    bar.width = 13
    res.add_chart(bar, f"B{site_last + 3}")
    landscape_fit(res, f"A1:Q{site_last + 21}")

    instructions_sheet(
        wb, "Horas extra · Cómo usar este archivo",
        "Junta los reportes de horas extra de Lima, Arequipa y Trujillo en una sola tabla, "
        "marca los errores (duplicados y excesos) y arma el resumen por sede y mes.",
        [
            "Versión final: en Datos > Obtener datos > Desde carpeta, elige la carpeta donde llegan los 3 archivos y combínalos (Power Query). Carga el resultado en la hoja Consolidado.",
            "Mientras tanto puedes pegar las filas de cada sede en la tabla Consolidado y copiar las fórmulas de G y H hasta la última fila.",
            "Ajusta el límite de horas en la hoja Parámetros si la política cambia.",
            "Revisa las filas en rojo antes de enviar: duplicados y personas sobre el límite.",
            "Envía la hoja Resumen al jefe de RR.HH.",
        ],
        [
            ("OK", "Fila válida: se suma en el resumen.", GOOD),
            ("Revisar: duplicado", "La misma persona, sede y mes ya aparece arriba: no se suma.", BAD),
            ("Revisar: supera el límite", "Se suma, pero alguien debe aprobarla.", BAD),
        ],
    )
    wb.active = wb.sheetnames.index("Resumen")
    path.parent.mkdir(parents=True, exist_ok=True)
    wb.save(path)


BUILDERS = {"facturas": build_invoices, "inventario": build_inventory, "horas_extra": build_overtime}


def unlink_label_formats(path: Path) -> None:
    """Make chart label number formats apply.

    openpyxl writes ``<c:numFmt formatCode="..."/>`` without ``sourceLinked``,
    so Excel falls back to the source cell format. Rewrite the chart parts
    with ``sourceLinked="0"`` so labels use the short format we asked for.
    """
    import os
    import re
    import tempfile
    import zipfile

    pattern = re.compile(rb'<((?:c:)?)numFmt formatCode="([^"]*)"\s*/>')
    fd, tmp_name = tempfile.mkstemp(suffix=".xlsx", dir=path.parent)
    os.close(fd)
    tmp = Path(tmp_name)
    with zipfile.ZipFile(path) as src, zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as dst:
        for item in src.infolist():
            data = src.read(item.filename)
            if item.filename.startswith("xl/charts/chart"):
                data = pattern.sub(rb'<\1numFmt formatCode="\2" sourceLinked="0"/>', data)
            dst.writestr(item, data)
    os.replace(tmp, path)


# ---------------------------------------------------------------------------
# Excel automation (Windows only)
# ---------------------------------------------------------------------------
def recalc_in_excel(paths: list[Path], previews_dir: Path | None) -> None:
    import win32com.client  # pywin32; only needed for --recalc

    excel = win32com.client.DispatchEx("Excel.Application")
    excel.Visible = False
    excel.DisplayAlerts = False
    try:
        for path in paths:
            wb = excel.Workbooks.Open(str(path))
            excel.CalculateFull()
            if previews_dir is not None:
                previews_dir.mkdir(parents=True, exist_ok=True)
                pdf = previews_dir / f"{path.stem}.pdf"
                wb.Worksheets("Resumen").ExportAsFixedFormat(0, str(pdf))
            wb.Save()
            wb.Close(SaveChanges=False)
            print(f"recalculado: {path.relative_to(ROOT)}")
    finally:
        excel.Quit()


def pdf_to_png(previews_dir: Path) -> None:
    import pymupdf  # only needed for --previews

    for pdf in sorted(previews_dir.glob("*.pdf")):
        with pymupdf.open(pdf) as doc:
            pix = doc[0].get_pixmap(dpi=110)
            png = pdf.with_suffix(".png")
            pix.save(png)
        pdf.unlink()
        print(f"vista previa: {png.relative_to(ROOT)}")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--recalc", action="store_true", help="recalculate and save in Microsoft Excel (Windows)")
    parser.add_argument("--previews", action="store_true", help="export PNG previews of each Resumen sheet (needs --recalc)")
    args = parser.parse_args(argv)
    if args.previews and not args.recalc:
        parser.error("--previews needs --recalc")

    for key, builder in BUILDERS.items():
        builder(WORKBOOKS[key])
        unlink_label_formats(WORKBOOKS[key])
        print(f"generado: {WORKBOOKS[key].relative_to(ROOT)}")
    if args.recalc:
        previews = ROOT / "docs" / "img" if args.previews else None
        recalc_in_excel(list(WORKBOOKS.values()), previews)
        if previews is not None:
            pdf_to_png(previews)
    return 0


if __name__ == "__main__":
    sys.exit(main())
