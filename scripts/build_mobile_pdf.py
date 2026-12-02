#!/usr/bin/env python3
"""
Script para conversão de Markdown para PDF com formatação otimizada para smartphones.
Salva automaticamente os PDFs na pasta pdf-cel/.

Uso:
  uv run --offline --with weasyprint --with markdown python3 build_mobile_pdf.py [arquivo.md ...]
"""

import sys
import os
import markdown
from weasyprint import HTML

CSS_MOBILE = """
@page {
    size: 110mm 200mm; /* Proporção ideal para tela de smartphone (aprox 9:16) */
    margin: 12mm 10mm 14mm 10mm;
    @bottom-center {
        content: counter(page);
        font-family: system-ui, -apple-system, sans-serif;
        font-size: 8pt;
        color: #94a3b8;
    }
}

* {
    box-sizing: border-box;
}

body {
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
    font-size: 9.5pt;
    line-height: 1.5;
    color: #1e293b;
    background-color: #ffffff;
}

h1 {
    font-size: 14pt;
    font-weight: 700;
    color: #0f172a;
    line-height: 1.25;
    margin-top: 0;
    margin-bottom: 8pt;
    padding-bottom: 6pt;
    border-bottom: 2pt solid #0284c7;
    page-break-after: avoid;
}

h2 {
    font-size: 11.5pt;
    font-weight: 700;
    color: #0369a1;
    margin-top: 14pt;
    margin-bottom: 6pt;
    padding-bottom: 3pt;
    border-bottom: 1px solid #e2e8f0;
    page-break-after: avoid;
}

h3 {
    font-size: 10pt;
    font-weight: 600;
    color: #334155;
    margin-top: 10pt;
    margin-bottom: 4pt;
    page-break-after: avoid;
}

p {
    margin-top: 0;
    margin-bottom: 6pt;
}

ul, ol {
    margin-top: 0;
    margin-bottom: 8pt;
    padding-left: 14pt;
}

li {
    margin-bottom: 3pt;
}

strong {
    font-weight: 600;
    color: #0f172a;
}

hr {
    border: none;
    border-top: 1px solid #e2e8f0;
    margin: 10pt 0;
}

table {
    width: 100%;
    border-collapse: collapse;
    margin: 8pt 0 10pt 0;
    font-size: 8pt;
    page-break-inside: auto;
}

tr {
    page-break-inside: avoid;
    page-break-after: auto;
}

th {
    background-color: #f1f5f9;
    color: #0f172a;
    font-weight: 600;
    text-align: left;
    padding: 4pt 5pt;
    border: 1px solid #cbd5e1;
    font-size: 7.8pt;
}

td {
    padding: 4pt 5pt;
    border: 1px solid #e2e8f0;
    vertical-align: top;
}

tbody tr:nth-child(even) {
    background-color: #f8fafc;
}

a {
    color: #0284c7;
    text-decoration: none;
}

code {
    font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
    font-size: 8pt;
    background-color: #f1f5f9;
    padding: 1pt 3pt;
    border-radius: 2pt;
    color: #0f172a;
}
"""

def convert_md_to_mobile_pdf(md_path, output_dir="pdf-cel"):
    if not os.path.exists(md_path):
        print(f"Erro: Arquivo '{md_path}' não encontrado.")
        return False

    os.makedirs(output_dir, exist_ok=True)
    base_name = os.path.splitext(os.path.basename(md_path))[0] + ".pdf"
    pdf_path = os.path.join(output_dir, base_name)
    
    with open(md_path, "r", encoding="utf-8") as f:
        md_text = f.read()

    html_body = markdown.markdown(
        md_text,
        extensions=["tables", "fenced_code", "nl2br", "toc"]
    )

    full_html = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<style>{CSS_MOBILE}</style>
</head>
<body>
{html_body}
</body>
</html>"""

    HTML(string=full_html).write_pdf(pdf_path)
    print(f"PDF gerado com sucesso: {pdf_path}")
    return True

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Uso: python3 build_mobile_pdf.py [arquivo.md ...]")
        raise SystemExit(1)

    for target in sys.argv[1:]:
        convert_md_to_mobile_pdf(target)
