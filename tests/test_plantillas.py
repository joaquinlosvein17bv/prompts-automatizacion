"""Checks that every prompt template keeps the standard structure.

The point of the library is that anyone can fill the [brackets] and always
get the same answer format. These tests protect that promise:

* every template has the five fixed blocks (ROL, CONTEXTO, ...);
* every filled example keeps all the fixed lines of its template untouched
  and leaves no [bracket] unfilled;
* every expected answer has one heading per item of FORMATO DE SALIDA.
"""

import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
TEMPLATES = ROOT / "plantillas"
EXAMPLES = ROOT / "ejemplos"

# example folder -> template it fills
EXAMPLE_TEMPLATE = {
    "01-facturas-por-cobrar": "01-automatizar-tarea-excel.md",
    "02-inventario-tareas": "02-inventario-tareas-repetitivas.md",
    "03-horas-extra-sedes": "03-consolidar-reportes.md",
}

SECTIONS = ["ROL:", "CONTEXTO:", "INSTRUCCIONES:", "FORMATO DE SALIDA:", "REGLAS:"]
REQUIRED_RULES = [
    "Si falta información, pregunta antes de proponer la solución.",
    "Usa lenguaje simple: lo leerá alguien que no es de sistemas.",
]
PLACEHOLDER = re.compile(r"\[[^\]]+\]")


def prompt_block(path: Path) -> str:
    """Return the text inside the first ```text fenced block."""
    match = re.search(r"```text\n(.*?)\n```", path.read_text(encoding="utf-8"), re.S)
    assert match, f"{path.name}: falta el bloque ```text con el prompt"
    return match.group(1)


def output_items(prompt: str) -> list[str]:
    """Bullet items listed under FORMATO DE SALIDA."""
    section = prompt.split("FORMATO DE SALIDA:", 1)[1].split("REGLAS:", 1)[0]
    return [line[2:].strip() for line in section.splitlines() if line.startswith("- ")]


TEMPLATE_FILES = sorted(TEMPLATES.glob("*.md"))


def test_there_are_at_least_two_templates():
    assert len(TEMPLATE_FILES) >= 2


@pytest.mark.parametrize("path", TEMPLATE_FILES, ids=lambda p: p.stem)
def test_template_has_fixed_sections_in_order(path):
    prompt = prompt_block(path)
    positions = [prompt.find(section) for section in SECTIONS]
    assert -1 not in positions, f"{path.name}: faltan secciones {SECTIONS}"
    assert positions == sorted(positions), f"{path.name}: secciones fuera de orden"
    assert prompt.startswith("ROL: Eres un analista de automatización de procesos")


@pytest.mark.parametrize("path", TEMPLATE_FILES, ids=lambda p: p.stem)
def test_template_has_placeholders_only_in_context(path):
    prompt = prompt_block(path)
    context = prompt.split("CONTEXTO:", 1)[1].split("INSTRUCCIONES:", 1)[0]
    rest = prompt.replace(context, "")
    assert PLACEHOLDER.search(context), f"{path.name}: el CONTEXTO no tiene [corchetes] para llenar"
    assert not PLACEHOLDER.search(rest), f"{path.name}: hay [corchetes] fuera del CONTEXTO"


@pytest.mark.parametrize("path", TEMPLATE_FILES, ids=lambda p: p.stem)
def test_template_has_required_rules_and_output(path):
    prompt = prompt_block(path)
    for rule in REQUIRED_RULES:
        assert rule in prompt, f"{path.name}: falta la regla '{rule}'"
    assert "No inventes" in prompt
    assert len(output_items(prompt)) >= 5


@pytest.mark.parametrize("example", sorted(EXAMPLE_TEMPLATE), ids=str)
def test_example_keeps_every_fixed_line(example):
    template = prompt_block(TEMPLATES / EXAMPLE_TEMPLATE[example])
    filled = prompt_block(EXAMPLES / example / "prompt.md")
    filled_lines = set(filled.splitlines())
    for line in template.splitlines():
        if line.strip() and not PLACEHOLDER.search(line):
            assert line in filled_lines, f"{example}: se cambió la línea fija «{line}»"


@pytest.mark.parametrize("example", sorted(EXAMPLE_TEMPLATE), ids=str)
def test_example_has_no_unfilled_placeholders(example):
    filled = prompt_block(EXAMPLES / example / "prompt.md")
    leftovers = PLACEHOLDER.findall(filled)
    assert not leftovers, f"{example}: quedaron campos sin llenar: {leftovers}"


@pytest.mark.parametrize("example", sorted(EXAMPLE_TEMPLATE), ids=str)
def test_expected_answer_follows_output_format(example):
    items = output_items(prompt_block(TEMPLATES / EXAMPLE_TEMPLATE[example]))
    answer = (EXAMPLES / example / "respuesta.md").read_text(encoding="utf-8")
    headings = re.findall(r"^## (.+)$", answer, re.M)
    assert headings == items, (
        f"{example}: los títulos de la respuesta deben ser exactamente {items}, "
        f"en ese orden; se encontró {headings}"
    )


@pytest.mark.parametrize("example", sorted(EXAMPLE_TEMPLATE), ids=str)
def test_example_folder_is_complete(example):
    folder = EXAMPLES / example
    assert (folder / "prompt.md").is_file()
    assert (folder / "respuesta.md").is_file()
    assert list(folder.glob("*.xlsx")), f"{example}: falta el Excel de la solución"
