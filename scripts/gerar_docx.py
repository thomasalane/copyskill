"""Gera um .docx com cara de documento escrito à mão a partir de um texto simples.

Uso: python scripts/gerar_docx.py entrada.txt saida.docx

Formato da entrada (UTF-8):
  # Título           -> título do documento, em negrito
  ## Seção           -> título de seção, em negrito
  - item             -> item de lista (use pouco)
  ---                -> o que vem depois começa numa página nova (ex.: anexo)
  linha em branco    -> separa parágrafos
  qualquer outra     -> parágrafo normal; linhas seguidas viram um parágrafo só

O resto do texto fica sem formatação: o negrito vai só nos títulos. Recusa (saída 1) texto com emoji ou
com sobras de Markdown (**, __, `, [x](link)), para o documento não parecer gerado. Títulos e texto ficam
pretos, numa fonte comum, sem cor, caixa ou tabela.
"""
import re
import sys
from pathlib import Path

from docx import Document
from docx.enum.text import WD_LINE_SPACING
from docx.oxml.ns import qn
from docx.shared import Pt, RGBColor

FONTE = "Calibri"
PRETO = RGBColor(0, 0, 0)
EMOJI = re.compile("[\U0001F000-\U0001FAFF\u2600-\u27BF\uFE0F\u200D]")
MARKDOWN = re.compile(r"\*\*|__|`|\[[^\]]*\]\([^)]*\)|^\s*[*+]\s|^#{3,}\s|^>\s", re.M)


def problemas(texto):
    erros = []
    for n, linha in enumerate(texto.splitlines(), 1):
        if EMOJI.search(linha):
            erros.append(f"linha {n}: emoji")
        if MARKDOWN.search(linha):
            erros.append(f"linha {n}: sobra de Markdown: {linha.strip()[:60]}")
    return erros


def fonte(run, tamanho, negrito=False):
    run.font.name = FONTE
    run.font.size = Pt(tamanho)
    run.font.bold = negrito
    run.font.color.rgb = PRETO
    run._element.get_or_add_rPr().get_or_add_rFonts().set(qn("w:eastAsia"), FONTE)


def documento():
    d = Document()
    normal = d.styles["Normal"]
    normal.font.name, normal.font.size, normal.font.color.rgb = FONTE, Pt(11), PRETO
    normal.element.get_or_add_rPr().get_or_add_rFonts().set(qn("w:eastAsia"), FONTE)
    normal.paragraph_format.space_after = Pt(8)
    normal.paragraph_format.line_spacing_rule = WD_LINE_SPACING.MULTIPLE
    normal.paragraph_format.line_spacing = 1.15
    return d


def gerar(texto, saida):
    d = documento()
    bloco = []
    nova_pagina = False

    def paragrafo(estilo=None):
        nonlocal nova_pagina
        p = d.add_paragraph(style=estilo)
        if nova_pagina:
            p.paragraph_format.page_break_before = True
            nova_pagina = False
        return p

    def fechar():
        if bloco:
            fonte(paragrafo().add_run(" ".join(bloco)), 11)
            bloco.clear()

    for linha in texto.splitlines():
        s = linha.strip()
        if not s:
            fechar()
        elif s == "---":
            fechar()
            nova_pagina = True
        elif s.startswith("## "):
            fechar()
            p = paragrafo()
            p.paragraph_format.space_before, p.paragraph_format.keep_with_next = Pt(12), True
            fonte(p.add_run(s[3:].strip()), 12, negrito=True)
        elif s.startswith("# "):
            fechar()
            p = paragrafo()
            p.paragraph_format.space_after = Pt(12)
            fonte(p.add_run(s[2:].strip()), 16, negrito=True)
        elif s.startswith("- "):
            fechar()
            p = paragrafo("List Bullet")
            p.paragraph_format.space_after = Pt(4)
            fonte(p.add_run(s[2:].strip()), 11)
        else:
            bloco.append(s)
    fechar()
    d.core_properties.author = ""
    d.core_properties.comments = ""
    d.save(saida)


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    entrada, saida = Path(sys.argv[1]), Path(sys.argv[2])
    texto = entrada.read_text(encoding="utf-8-sig")
    erros = problemas(texto)
    if erros:
        print("Não gerei. Corrija o texto e rode de novo:", *erros, sep="\n  ", file=sys.stderr)
        sys.exit(1)
    saida.parent.mkdir(parents=True, exist_ok=True)
    gerar(texto, saida)
    print(saida)


if __name__ == "__main__":
    main()
