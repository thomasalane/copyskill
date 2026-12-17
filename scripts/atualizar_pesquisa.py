#!/usr/bin/env python3
"""Atualiza o repositório da skill de pesquisa (arquiteto-de-pesquisa) e roda a auditoria.

Uso: python3 scripts/atualizar_pesquisa.py [CAMINHO/DO/arquiteto-de-pesquisa]
     (no Windows: python)

Caminho do repositório, nesta ordem: argumento, variável ARQUITETO_PESQUISA,
~/arquiteto-de-pesquisa.

Faz git fetch. Se o repositório estiver atrás do remoto, sem commit local e sem
alteração em arquivo versionado, faz git pull --ff-only; em qualquer outro caso
não puxa nada. Depois roda scripts/auditar_spy.py contra a versão auditada em
references/ponte-spy.md. Além do git pull, não altera nada.

Saída: 0 = em dia e sem mudanças para revisar; 1 = há mudanças para revisar na
ponte; 2 = erro (não significa "sem mudanças").
"""
import os
import pathlib
import subprocess
import sys

AUDITORIA = pathlib.Path(__file__).resolve().parent / "auditar_spy.py"
PADRAO = pathlib.Path.home() / "arquiteto-de-pesquisa"
CLONE = "https://github.com/Oseias623/arquiteto-de-pesquisa.git"


def git(repo, *args):
    r = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True,
                       encoding="utf-8", errors="replace")
    if r.returncode != 0:
        raise RuntimeError(f"git {' '.join(args)}: {r.stderr.strip()}")
    return r.stdout.strip()


def falha(msg):
    print(f"ERRO: {msg}")
    print("A atualização não foi concluída. Isso não significa que não houve mudanças.")
    return 2


def atualizar(repo):
    """Traz o remoto por fast-forward. Retorna None se deu certo, ou o motivo de não ter puxado."""
    remoto = git(repo, "rev-parse", "--abbrev-ref", "--symbolic-full-name", "@{u}")
    git(repo, "fetch", "--quiet")
    local, atras = map(int, git(repo, "rev-list", "--left-right", "--count", "HEAD...@{u}").split())
    antes = git(repo, "rev-parse", "--short", "HEAD")
    if atras == 0:
        print(f"Pesquisa em dia com {remoto} ({antes}).")
        return None
    if local:
        return (f"o repositório tem {local} commit(s) local(is) e está {atras} atrás de {remoto}; "
                "git pull não foi feito. Resolva à mão.")
    sujos = git(repo, "status", "--porcelain", "--untracked-files=no")
    if sujos:
        return f"há alteração local em arquivo versionado; git pull não foi feito:\n{sujos}"
    git(repo, "pull", "--ff-only", "--quiet")
    depois = git(repo, "rev-parse", "--short", "HEAD")
    print(f"Pesquisa atualizada: {antes} -> {depois} ({atras} commit(s) de {remoto}).")
    return None


def main():
    # Console Windows (cp1252) não pode derrubar a atualização por causa de um caractere.
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass
    if len(sys.argv) > 2 or sys.argv[1:] in (["-h"], ["--help"]):
        print(__doc__)
        return 2
    alvo = sys.argv[1] if len(sys.argv) == 2 else os.environ.get("ARQUITETO_PESQUISA") or PADRAO
    repo = pathlib.Path(alvo).expanduser()
    if not (repo / ".git").exists():
        return falha(f"repositório de pesquisa não encontrado em {repo}. Clone com: git clone {CLONE} \"{repo}\"")
    try:
        motivo = atualizar(repo)
    except Exception as e:  # erro nunca vira "sem mudanças"
        return falha(e)
    if motivo:
        return falha(motivo)
    print(flush=True)
    return subprocess.run([sys.executable, str(AUDITORIA), str(repo)],
                          env={**os.environ, "PYTHONIOENCODING": "utf-8"}).returncode


if __name__ == "__main__":
    try:
        codigo = main()
    except Exception as e:  # erro inesperado sai como 2, nunca como 0 ou 1
        print(f"ERRO inesperado: {e!r}")
        print("A atualização não foi concluída. Isso não significa que não houve mudanças.")
        codigo = 2
    sys.exit(codigo)
