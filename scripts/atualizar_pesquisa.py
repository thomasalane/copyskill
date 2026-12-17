#!/usr/bin/env python3
"""Atualiza a skill de pesquisa incluída em pesquisa/ e roda a auditoria da ponte.

Uso: python3 scripts/atualizar_pesquisa.py

pesquisa/ é uma cópia (git subtree) de Oseias623/arquiteto-de-pesquisa. O script
busca a versão atual do repositório original. Se houver novidade e este
repositório não tiver alteração pendente, junta as mudanças em pesquisa/ com um
commit local. Depois roda scripts/auditar_spy.py contra a versão auditada em
references/ponte-spy.md. Não faz git push.

Saída: 0 = em dia e sem mudanças para revisar; 1 = há mudanças para revisar na
ponte; 2 = erro (não significa "sem mudanças").
"""
import subprocess
import sys

from auditar_spy import PREFIXO, RAIZ, auditar, git, saida_utf8, versao_incorporada

ORIGEM = "https://github.com/Oseias623/arquiteto-de-pesquisa.git"
REF = "refs/pesquisa/main"  # guarda o histórico original, que a auditoria compara


def atualizar():
    """Junta a versão atual do original em pesquisa/. Lança RuntimeError se não der."""
    atual = versao_incorporada(RAIZ)
    git(RAIZ, "fetch", "--quiet", "--no-tags", ORIGEM, "+refs/heads/main:" + REF)
    nova = git(RAIZ, "rev-parse", REF)
    if nova == atual:
        print(f"Pesquisa em dia com o original ({atual[:7]}).")
        return
    if subprocess.run(["git", "-C", str(RAIZ), "merge-base", "--is-ancestor", atual, nova]).returncode != 0:
        raise RuntimeError(f"o histórico do original foi reescrito ({atual[:7]} não está em {nova[:7]}). Resolva à mão.")
    pendentes = git(RAIZ, "status", "--porcelain", "--untracked-files=no")
    if pendentes:
        raise RuntimeError(f"há versão nova ({nova[:7]}), mas este repositório tem alteração pendente:\n{pendentes}")
    antes = git(RAIZ, "rev-parse", "HEAD")
    try:
        git(RAIZ, "subtree", "merge", "--prefix=" + PREFIXO, "--squash",
            "-m", f"chore: atualiza pesquisa/ para {nova[:7]}", REF)
    except RuntimeError as e:
        # Sem alteração pendente (conferido acima), desfazer o merge volta exatamente a `antes`.
        subprocess.run(["git", "-C", str(RAIZ), "merge", "--abort"], capture_output=True)
        if git(RAIZ, "rev-parse", "HEAD") != antes or git(RAIZ, "status", "--porcelain", "--untracked-files=no"):
            raise RuntimeError(f"a junção falhou e o repositório ficou no meio do caminho. Resolva à mão.\n{e}")
        raise RuntimeError(f"conflito ao juntar {nova[:7]}; nada foi alterado.\n{e}")
    print(f"Pesquisa atualizada: {atual[:7]} -> {nova[:7]} (commit local feito, falta git push).")


def main():
    saida_utf8()
    if len(sys.argv) != 1:
        print(__doc__)
        return 2
    try:
        atualizar()
    except Exception as e:  # erro nunca vira "sem mudanças"
        print(f"ERRO: {e}")
        print("A atualização não foi concluída. Isso não significa que não houve mudanças.")
        return 2
    print()
    return auditar()


if __name__ == "__main__":
    try:
        codigo = main()
    except Exception as e:  # erro inesperado sai como 2, nunca como 0 ou 1
        print(f"ERRO inesperado: {e!r}")
        print("A atualização não foi concluída. Isso não significa que não houve mudanças.")
        codigo = 2
    sys.exit(codigo)
