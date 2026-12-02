#!/usr/bin/env python3
"""
Converte um Markdown com tabelas largas em uma versao "cards", pensada para
leitura vertical no celular. Cada linha de tabela vira um bloco com rotulos,
sem tabela de varias colunas.

Uso:
  python3 build_mobile_cards.py entrada.md [saida.md]

Depois, gere o PDF com o build_mobile_pdf.py:
  uv run --offline --with weasyprint --with markdown python3 build_mobile_pdf.py saida.md
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

_SEPARATOR = re.compile(r"^\|?\s*:?-{2,}:?\s*(\|\s*:?-{2,}:?\s*)+\|?\s*$")
_FULL_BOLD = re.compile(r"^\*\*(.+)\*\*$", re.DOTALL)


def split_row(line: str) -> list[str]:
    line = line.strip()
    if line.startswith("|"):
        line = line[1:]
    if line.endswith("|"):
        line = line[:-1]
    return [cell.strip() for cell in line.split("|")]


def clean_cell(cell: str) -> str:
    # Evita negrito aninhado quando o rotulo tambem vai em negrito.
    match = _FULL_BOLD.match(cell)
    return match.group(1) if match else cell


def render_card(headers: list[str], cells: list[str]) -> str:
    n = max(len(headers), len(cells))
    title_header = headers[0] if headers else ""
    title_cell = clean_cell(cells[0]) if cells else ""
    if title_cell:
        lines = [f"**{title_header}: {title_cell}**", ""]
    else:
        lines = [f"**{title_header}**", ""]
    for i in range(1, n):
        header = headers[i] if i < len(headers) else ""
        cell = cells[i] if i < len(cells) else ""
        if not cell:
            continue
        label = f"**{header}:** " if header else ""
        lines.append(f"- {label}{clean_cell(cell)}")
    return "\n".join(lines)


def convert(text: str) -> str:
    lines = text.splitlines()
    out: list[str] = []
    i = 0
    while i < len(lines):
        line = lines[i]
        starts_table = (
            line.strip().startswith("|")
            and i + 1 < len(lines)
            and _SEPARATOR.match(lines[i + 1].strip()) is not None
        )
        if not starts_table:
            out.append(line)
            i += 1
            continue

        headers = split_row(line)
        i += 2
        rows: list[list[str]] = []
        while i < len(lines) and lines[i].strip().startswith("|"):
            rows.append(split_row(lines[i]))
            i += 1

        if out and out[-1].strip():
            out.append("")
        for row in rows:
            out.append(render_card(headers, row))
            out.append("")
    return "\n".join(out).rstrip() + "\n"


def main() -> None:
    if len(sys.argv) < 2:
        print(__doc__)
        raise SystemExit(1)
    src = Path(sys.argv[1])
    dst = Path(sys.argv[2]) if len(sys.argv) > 2 else src.with_name(f"{src.stem}-mobile.md")
    dst.write_text(convert(src.read_text(encoding="utf-8")), encoding="utf-8")
    print(f"Gerado: {dst}")


if __name__ == "__main__":
    main()
