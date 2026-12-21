"""Gera um .docx com cara de documento escrito à mão a partir de um texto simples.

Uso: python scripts/gerar_docx.py entrada.txt saida.docx [--checagens checagens.txt]

Trava: saída que começa com "Brief" passa por conferir.confere_brief; saída que começa com "Copy"
exige --checagens e passa por conferir.confere_copy. Faltando passo, não gera (saída 1).

Formato da entrada (UTF-8):
  # Título           -> título do documento, em negrito
  ## Seção           -> título de seção, em negrito
  - item             -> item de lista (use pouco)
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

sys.path.insert(0, str(Path(__file__).resolve().parent))
import conferir  # noqa: E402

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

    def fechar():
        if bloco:
            fonte(d.add_paragraph().add_run(" ".join(bloco)), 11)
            bloco.clear()

    for linha in texto.splitlines():
        s = linha.strip()
        if not s:
            fechar()
        elif s.startswith("## "):
            fechar()
            p = d.add_paragraph()
            p.paragraph_format.space_before, p.paragraph_format.keep_with_next = Pt(12), True
            fonte(p.add_run(s[3:].strip()), 12, negrito=True)
        elif s.startswith("# "):
            fechar()
            p = d.add_paragraph()
            p.paragraph_format.space_after = Pt(12)
            fonte(p.add_run(s[2:].strip()), 16, negrito=True)
        elif s.startswith("- "):
            fechar()
            p = d.add_paragraph(style="List Bullet")
            p.paragraph_format.space_after = Pt(4)
            fonte(p.add_run(s[2:].strip()), 11)
        else:
            bloco.append(s)
    fechar()
    d.core_properties.author = ""
    d.core_properties.comments = ""
    d.save(saida)


def main():
    args = sys.argv[1:]
    checagens = None
    if "--checagens" in args:
        i = args.index("--checagens")
        if i + 1 >= len(args):
            sys.exit(__doc__)
        checagens = Path(args[i + 1])
        del args[i:i + 2]
    if len(args) != 2:
        sys.exit(__doc__)
    entrada, saida = Path(args[0]), Path(args[1])
    texto = entrada.read_text(encoding="utf-8-sig")
    erros = problemas(texto)
    tipo = conferir.norm(saida.name)
    if tipo.startswith("brief"):
        erros += conferir.confere_brief(texto)
    elif tipo.startswith("copy"):
        if checagens is None:
            erros.append("copy só sai com as checagens: rode de novo com --checagens <arquivo>")
        else:
            sigla = re.search(r"\(([a-z]{2})\)\.docx$", tipo)
            erros += conferir.confere_copy(texto, checagens.read_text(encoding="utf-8-sig"),
                                           sigla.group(1) if sigla else None)
    if erros:
        print("Não gerei. Corrija o texto e rode de novo:", *erros, sep="\n  ", file=sys.stderr)
        sys.exit(1)
    saida.parent.mkdir(parents=True, exist_ok=True)
    gerar(texto, saida)
    print(saida)


if __name__ == "__main__":
    main()
