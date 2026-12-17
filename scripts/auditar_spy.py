#!/usr/bin/env python3
"""Auditoria somente leitura da skill de pesquisa incluída em pesquisa/.

Uso: python3 scripts/auditar_spy.py

Lê a versão auditada em references/ponte-spy.md, compara com a versão do
repositório original (Oseias623/arquiteto-de-pesquisa) que está em pesquisa/ e
lista o que mudou, com a seção da ponte a revisar. Não atualiza, não altera
arquivos e não aprova versões. Num clone novo, rode antes o
scripts/atualizar_pesquisa.py, que baixa o histórico do original.

Saída: 0 = sem mudanças; 1 = há mudanças para revisar; 2 = erro (não
significa "sem mudanças").
"""
import pathlib
import re
import subprocess
import sys

RAIZ = pathlib.Path(__file__).resolve().parent.parent
PREFIXO = "pesquisa"
PONTE = RAIZ / "references" / "ponte-spy.md"
PASTAS = [".claude/skills/pesquisa-produto-automatica/", ".claude/agents/"]

# (padrão no caminho, o que conferir, seção da ponte). O primeiro que casar vale.
MAPA = [
    ("references/brief.md", "perguntas, ordem e idioma do brief", "2, 4"),
    ("references/research-observations.md", "decisões do autor", "1"),
    ("references/ux-brief-externo.md", "decisões do autor e brief externo", "1"),
    ("scripts/human_delivery.py", "condições do brief executável", "1"),
    ("references/regras.md", "claims, frases do público, depoimento", "2"),
    ("references/breakthrough.md", "estados dos claims", "2"),
    ("scripts/breakthrough.py", "estados dos claims", "2"),
    ("references/advertorial.md", "claims, depoimento, destino", "2, 5"),
    ("references/planilha.md", "abas, colunas, blocos de autoria", "3"),
    ("scripts/montar_planilha.py", "abas, colunas, blocos de autoria", "3"),
    ("scripts/research_observations.py", "classificação das observações", "1, 3"),
    ("scripts/ganchos_falados.py", "origem dos ganchos", "3"),
    ("scripts/banco_ganchos.py", "origem dos ganchos", "3"),
    ("scripts/transcrever.py", "origem dos ganchos e transcrições", "3"),
    (".claude/agents/", "conteúdo das abas e nomes dos papéis", "3, 7"),
    ("pesquisa-produto-automatica/SKILL.md", "caminhos, papéis, navegador e fronteira entre as etapas", "7 e SKILL.md da escrita"),
]
STATUS = {"A": "novo", "M": "alterado", "D": "removido", "R": "renomeado", "C": "copiado", "T": "tipo alterado"}


def git(repo, *args):
    r = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True,
                       encoding="utf-8", errors="replace")
    if r.returncode != 0:
        raise RuntimeError(f"git {args[0]}: {(r.stderr.strip() or r.stdout.strip())}")
    return r.stdout.strip()


def saida_utf8():
    # Console Windows (cp1252) não pode derrubar o script por causa de um caractere.
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass


def versao_incorporada(repo):
    """Commit do repositório original que está em pesquisa/ (registrado pelo git subtree)."""
    msg = git(repo, "log", "-1", "--format=%B", "--grep=^git-subtree-dir: " + PREFIXO + "/*$")
    m = re.search(r"^git-subtree-split: ([0-9a-f]{40})$", msg, re.M)
    if not m:
        raise RuntimeError("não achei no histórico do Git qual versão da pesquisa está em pesquisa/")
    return m.group(1)


def auditar():
    try:
        m = re.search(r"\*\*Versão auditada:\*\*\s*`([0-9a-f]{7,40})`", PONTE.read_text(encoding="utf-8"))
        if not m:
            raise RuntimeError(f"versão auditada não encontrada em {PONTE}")
        base = m.group(1)
        atual = versao_incorporada(RAIZ)
        git(RAIZ, "cat-file", "-e", base + "^{commit}")
        diff = git(RAIZ, "diff", "--name-status", "-M", base, atual, "--", *[":(top)" + p for p in PASTAS])
        igual = git(RAIZ, "rev-parse", base + "^{commit}") == atual
    except Exception as e:  # erro nunca vira "sem mudanças"
        print(f"ERRO: {e}")
        print("A auditoria não foi concluída. Isso não significa que não houve mudanças.")
        return 2

    linhas = [l.split("\t") for l in diff.splitlines() if l.strip()]
    print(f"Versão auditada: {base}  ->  versão em pesquisa/: {atual[:7]}")
    if not linhas:
        if igual:
            print("A versão auditada já é a atual. Nada a revisar.")
        else:
            print("Sem mudanças na skill de pesquisa nem nos papéis. Pode atualizar a versão auditada para", atual[:7])
        return 0
    print(f"{len(linhas)} arquivo(s) mudaram:\n")
    for partes in linhas:
        cod, caminhos = partes[0], partes[1:]
        caminho = caminhos[-1]
        tipo = STATUS.get(cod[0], cod)
        alvo = next(((o, s) for p, o, s in MAPA if p in caminho or (len(caminhos) > 1 and p in caminhos[0])),
                    ("ler e decidir se afeta a integração", "-"))
        nome = " -> ".join(caminhos)
        print(f"- [{tipo}] {nome}\n    conferir: {alvo[0]} | seção da ponte: {alvo[1]}")
    print("\nRevise as seções indicadas. Só troque a versão auditada depois de conferir.")
    return 1


def main():
    saida_utf8()
    if len(sys.argv) != 1:
        print(__doc__)
        return 2
    return auditar()


if __name__ == "__main__":
    try:
        codigo = main()
    except Exception as e:  # erro inesperado sai como 2, nunca como 1 ("há mudanças")
        print(f"ERRO inesperado: {e!r}")
        print("A auditoria não foi concluída. Isso não significa que não houve mudanças.")
        codigo = 2
    sys.exit(codigo)
