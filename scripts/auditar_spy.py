#!/usr/bin/env python3
"""Auditoria somente leitura da skill de pesquisa (arquiteto-de-pesquisa).

Uso: python3 scripts/auditar_spy.py CAMINHO/DO/arquiteto-de-pesquisa

Lê a versão auditada em references/ponte-spy.md, compara com o HEAD do
repositório de pesquisa e lista o que mudou, com a seção da ponte a revisar.
Não faz git pull, não altera arquivos e não aprova versões.

Saída: 0 = sem mudanças; 1 = há mudanças para revisar; 2 = erro (não
significa "sem mudanças").
"""
import pathlib
import re
import subprocess
import sys

PONTE = pathlib.Path(__file__).resolve().parent.parent / "references" / "ponte-spy.md"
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
    (".claude/agents/", "conteúdo das abas", "3"),
    ("pesquisa-produto-automatica/SKILL.md", "expectativa da etapa 3 e fronteira entre as skills", "SKILL.md da escrita"),
]
STATUS = {"A": "novo", "M": "alterado", "D": "removido", "R": "renomeado", "C": "copiado", "T": "tipo alterado"}


def git(repo, *args):
    r = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(f"git {' '.join(args)}: {r.stderr.strip()}")
    return r.stdout


def main():
    # Console Windows (cp1252) não pode derrubar a auditoria por causa de um caractere.
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    repo = pathlib.Path(sys.argv[1])
    try:
        m = re.search(r"\*\*Versão auditada:\*\*\s*`([0-9a-f]{7,40})`", PONTE.read_text(encoding="utf-8"))
        if not m:
            raise RuntimeError(f"versão auditada não encontrada em {PONTE}")
        base = m.group(1)
        git(repo, "cat-file", "-e", base + "^{commit}")
        head = git(repo, "rev-parse", "--short", "HEAD").strip()
        diff = git(repo, "diff", "--name-status", "-M", base, "HEAD", "--", *[":(top)" + p for p in PASTAS])
    except Exception as e:  # erro nunca vira "sem mudanças"
        print(f"ERRO: {e}")
        print("A auditoria não foi concluída. Isso não significa que não houve mudanças.")
        return 2

    linhas = [l.split("\t") for l in diff.splitlines() if l.strip()]
    print(f"Versão auditada: {base}  ->  HEAD: {head}")
    if not linhas:
        if git(repo, "rev-parse", base + "^{commit}") == git(repo, "rev-parse", "HEAD"):
            print("A versão auditada já é o HEAD. Nada a revisar.")
            return 0
        print("Sem mudanças na skill de pesquisa nem nos agentes. Pode atualizar a versão auditada para", head)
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


if __name__ == "__main__":
    try:
        codigo = main()
    except Exception as e:  # erro inesperado sai como 2, nunca como 1 ("há mudanças")
        print(f"ERRO inesperado: {e!r}")
        print("A auditoria não foi concluída. Isso não significa que não houve mudanças.")
        codigo = 2
    sys.exit(codigo)
