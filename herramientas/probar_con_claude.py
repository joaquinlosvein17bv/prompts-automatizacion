"""Run the manual test cases of docs/guia-de-pruebas.md against Claude.

Usage (from the repository root, with Claude Code installed and logged in):

    python -m herramientas.probar_con_claude

Each prompt is sent through the Claude Code CLI with a minimal system prompt,
no tools, no MCP servers and no user settings, from an empty folder, so the
answer comes from the model alone. Raw answers are saved in
``pruebas-claude/<fecha>/`` and the automatic checks in ``resultados.json``.

Cases that need judgement (no invented columns, simple language, order of
preference) are reviewed by reading the saved answers; see
``pruebas-claude/README.md``.
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXAMPLES = ROOT / "ejemplos"
OUT = ROOT / "pruebas-claude"

SYSTEM_PROMPT = "You are Claude, an AI assistant made by Anthropic."
CLAUDE_FLAGS = [
    "--system-prompt", SYSTEM_PROMPT,
    "--setting-sources", "",
    "--tools", "",
    "--strict-mcp-config",
    "--disable-slash-commands",
    "--no-session-persistence",
    "--output-format", "json",
]

# Field of the CONTEXTO that holds the sample data, per example.
DATA_FIELD = {
    "01-facturas-por-cobrar": "- Ejemplo de datos (sin información confidencial):",
    "02-inventario-tareas": "- Lista de tareas (una por línea):",
    "03-horas-extra-sedes": "- Ejemplo de datos (sin información confidencial):",
}

# Numbers a correct answer must contain. Only template 02 asks the model to
# calculate totals; templates 01 and 03 ask for formulas, so case 6 does not
# apply to them.
EXPECTED_NUMBERS = {
    "02-inventario-tareas": {"horas totales": "145", "horas automatizables": "65", "horas del top 3": "48.3"},
}

FORMULA = re.compile(r"=\s*(SI|SUMAR\.SI|CONTAR\.SI|IF|SUMIFS|COUNTIFS|BUSCARV|VLOOKUP|INDICE|INDEX)\b", re.I)


def prompt_block(path: Path) -> str:
    match = re.search(r"```text\n(.*?)\n```", path.read_text(encoding="utf-8"), re.S)
    return match.group(1)


def output_items(prompt: str) -> list[str]:
    section = prompt.split("FORMATO DE SALIDA:", 1)[1].split("REGLAS:", 1)[0]
    return [line[2:].strip() for line in section.splitlines() if line.startswith("- ")]


def without_data(prompt: str, field: str) -> str:
    """Empty the sample-data field: drop its indented lines and leave it blank."""
    lines, out, skipping = prompt.splitlines(), [], False
    for line in lines:
        if line.startswith(field):
            out.append(field)
            skipping = True
            continue
        if skipping and line.startswith("  "):
            continue
        skipping = False
        out.append(line)
    return "\n".join(out)


def normalize(text: str) -> str:
    text = re.sub(r"[*_`#>]", "", text).strip()
    text = re.sub(r"^\d+[.)]\s*", "", text)
    return text.rstrip(":").strip().lower()


def headings_in_order(answer: str, items: list[str]) -> bool:
    """True when every output item appears as its own line, in order.

    A trailing hint in parentheses such as "(tabla)" describes the content,
    not the title, so it is not required in the heading.
    """
    lines = [normalize(line) for line in answer.splitlines() if line.strip()]
    position = -1
    for item in items:
        target = normalize(re.sub(r"\s*\([^)]*\)\s*$", "", item))
        found = next((i for i, line in enumerate(lines) if i > position and line.startswith(target)), None)
        if found is None:
            return False
        position = found
    return True


def contains_number(answer: str, number: str) -> bool:
    """Find a number written as 21,060.50 / 21060.5 / 21.060,50 / 48,3 ..."""
    whole, _, decimals = number.partition(".")
    decimals = decimals.rstrip("0")
    for match in re.finditer(r"\d[\d.,]*\d|\d", answer):
        token = match.group()
        for decimal_sep, thousands_sep in ((".", ","), (",", ".")):
            int_raw, _, dec_part = token.partition(decimal_sep)
            groups = int_raw.split(thousands_sep)
            if len(groups) > 1 and (len(groups[0]) > 3 or any(len(g) != 3 for g in groups[1:])):
                continue  # not a valid thousands grouping, e.g. "6.5" is not 65
            if "".join(groups) == whole and dec_part.rstrip("0") == decimals:
                return True
    return False


def ask_claude(prompt: str, workdir: Path) -> dict:
    exe = shutil.which("claude")
    if exe is None:
        raise SystemExit("No se encontró el comando `claude` (Claude Code).")
    proc = subprocess.run(
        [exe, "-p", *CLAUDE_FLAGS], input=prompt, capture_output=True,
        text=True, encoding="utf-8", cwd=workdir, timeout=600,
    )
    data = json.loads(proc.stdout)
    if data.get("is_error"):
        raise RuntimeError(data.get("result"))
    return {"answer": data["result"], "model": ", ".join(data.get("modelUsage", {})) or "desconocido"}


def save(folder: Path, name: str, prompt: str, reply: dict) -> None:
    text = (
        f"# {name}\n\n- Modelo: `{reply['model']}`\n- Fecha: {date.today().isoformat()}\n"
        f"- Comando: `claude -p {' '.join(CLAUDE_FLAGS[:2])} ...` (sin herramientas, sin MCP, sin ajustes de usuario)\n\n"
        f"## Prompt enviado\n\n```text\n{prompt}\n```\n\n## Respuesta de Claude\n\n{reply['answer']}\n"
    )
    (folder / f"{name}.md").write_text(text, encoding="utf-8")


def load_saved(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    model = re.search(r"- Modelo: `([^`]*)`", text).group(1)
    return {"model": model, "answer": text.split("## Respuesta de Claude\n\n", 1)[1]}


def evaluate(jobs: list[tuple], replies: list[dict]) -> dict:
    results: dict = {}
    for (example, case, _prompt), reply in zip(jobs, replies):
        items = output_items(prompt_block(EXAMPLES / example / "prompt.md"))
        entry = results.setdefault(example, {"modelo": reply["model"]})
        answer = reply["answer"]
        if case.startswith("caso1"):
            entry[f"{case}: secciones en orden"] = headings_in_order(answer, items)
            if example in EXPECTED_NUMBERS:
                entry[f"{case}: números esperados (caso 6)"] = {
                    label: contains_number(answer, number)
                    for label, number in EXPECTED_NUMBERS[example].items()
                }
        else:
            entry["caso2: hace preguntas"] = "?" in answer
            entry["caso2: no propone fórmulas"] = not FORMULA.search(answer)
    return results


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--solo-evaluar", metavar="FECHA",
                        help="re-evaluate answers already saved in pruebas-claude/FECHA without calling Claude")
    args = parser.parse_args(argv)
    folder = OUT / (args.solo_evaluar or date.today().isoformat())
    folder.mkdir(parents=True, exist_ok=True)
    jobs = []
    for example, field in DATA_FIELD.items():
        prompt = prompt_block(EXAMPLES / example / "prompt.md")
        jobs += [
            (example, "caso1-corrida1", prompt),
            (example, "caso1-corrida2", prompt),
            (example, "caso2-sin-datos", without_data(prompt, field)),
        ]

    if args.solo_evaluar:
        replies = [load_saved(folder / f"{example}-{case}.md") for example, case, _ in jobs]
    else:
        workdir = Path(tempfile.mkdtemp(prefix="prueba-claude-"))
        with ThreadPoolExecutor(max_workers=3) as pool:
            replies = list(pool.map(lambda job: ask_claude(job[2], workdir), jobs))
        shutil.rmtree(workdir, ignore_errors=True)
        for (example, case, prompt), reply in zip(jobs, replies):
            save(folder, f"{example}-{case}", prompt, reply)

    results = evaluate(jobs, replies)
    (folder / "resultados.json").write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(results, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
