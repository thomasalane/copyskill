"""Confere se o brief e a copy passaram por todos os passos da skill, antes de virar Word.

O gerar_docx.py chama este arquivo sozinho:
  - saída "Brief ..."  -> confere_brief(texto do brief geral do produto)
  - saída "Copy ..."   -> confere_copy(texto da copy, texto das checagens); exige --checagens.
                          O Word da copy tem só a copy (H1, corpo, CTA, briefing de edição, peças e, se
                          pedidos, hooks alternativos); seções de mapa, pendências, decisões ou riscos
                          são recusadas. Anúncio de texto (dito na linha do topo) não tem briefing.

Também roda direto:
  python scripts/conferir.py brief brief.txt
  python scripts/conferir.py copy copy.txt checagens.txt

Cada função devolve a lista de problemas; lista vazia = passou.
"""
import re
import sys
import unicodedata
from pathlib import Path


def norm(s):
    s = unicodedata.normalize("NFKD", s)
    return "".join(c for c in s if not unicodedata.combining(c)).lower().strip()


def secoes(texto):
    """[(titulo, [linhas])] para cada '## ' do texto."""
    out, atual = [], None
    for linha in texto.splitlines():
        if linha.startswith("## "):
            atual = (linha[3:].strip(), [])
            out.append(atual)
        elif atual is not None:
            atual[1].append(linha)
    return out


def paragrafos(linhas):
    """Parágrafos como o gerar_docx.py monta: linhas seguidas juntam; '- ' é um parágrafo só."""
    out, bloco = [], []
    for linha in linhas:
        s = linha.strip()
        if not s:
            if bloco:
                out.append(" ".join(bloco))
                bloco = []
        elif s.startswith("- "):
            if bloco:
                out.append(" ".join(bloco))
                bloco = []
            out.append(s[2:])
        else:
            bloco.append(s)
    if bloco:
        out.append(" ".join(bloco))
    return out


# ---------------------------------------------------------------- brief

# Perguntas do brief geral do produto (SKILL.md, "Brief geral do produto"). Ideia, avatar, formato,
# referência e teste ficam no mini brief de cada copy, no chat, e não são conferidos aqui.
PERGUNTAS_BRIEF = [
    ("público (Who are we speaking to?)", ["speaking to", "falando"]),
    ("nível de consciência e sofisticação", ["awareness", "consciencia"]),
    ("evidências do mercado", ["evidence", "evidencia"]),
    ("objeções ou crenças", ["objection", "objec"]),
    ("promessas do produto", ["claims", "promessas"]),
    ("página de destino", ["advertorial", "landing page", "pagina de destino"]),
]


def confere_brief(texto):
    titulos = [norm(t) for t, _ in secoes(texto)]
    erros = []
    for nome, chaves in PERGUNTAS_BRIEF:
        if not any(any(c in t for c in chaves) for t in titulos):
            erros.append(f"falta a pergunta do brief: {nome}")
    return erros


# ---------------------------------------------------------------- copy

HOOK = ["chamar atencao", "segmentar", "promessa", "dor ou beneficio", "curiosidade"]
CUB = ["confuso", "incrivel demais", "chato"]
BLOCOS = {
    "corpo inteiro": ["aterrissagem", "continuidade", "escolha", "identificacao", "sustentacao", "beneficio",
                      "especificidade", "direcao"],
    "cta": ["acao clara", "destino", "sem suplica", "reativar o problema", "contraste", "curiosidade"],
    "quatro pilares": ["big idea", "big promise", "prova", "oferta"],
    "auto-revisao": ["clareza", "energia", "especificidade", "redundancia", "credibilidade",
                     "perguntas", "fala natural"],
    "coerencia": ["promessa do hook", "looping", "prova inventada", "motor do cta",
                  "pecas e destino", "briefing e fala", "tempo de locucao"],
}
# Têm de ser "sim": sem isso, a copy volta para a etapa.
OBRIGATORIOS = {("corpo inteiro", "aterrissagem"), ("cta", "acao clara"), ("cta", "destino"),
                ("cta", "sem suplica"), ("quatro pilares", "big idea"), ("auto-revisao", "fala natural")}
CITAM = {("corpo inteiro", "aterrissagem"), ("auto-revisao", "perguntas")}  # "sim" cita o trecho
FECHAMENTO = ["reativar o problema", "contraste", "curiosidade"]
PALAVRAS_VIDEO_LONGO = 150  # mais que isso passa de 1 minuto de locução
SUSTENTA = "fala se sustenta"
SO_VIDEO = {("coerencia", "briefing e fala")}
LIVRES = ["o que a revisao mudou"]
MIN_DISPUTA = 10  # candidatos escritos antes de escolher o hook
DECIDIDO = re.compile(r"hook ja decidido:\s*\S+")
GENERICO = {"ok", "atende", "cumpre", "certo", "tudo certo", "sim", "nao", "n/a", "-", "feito", "confere"}
ASPAS = re.compile(r"[\"“”]")
ITEM = re.compile(r"^-\s*([^:]+):\s*(.*)$")


def itens(linhas):
    out = {}
    for linha in linhas:
        m = ITEM.match(linha.strip())
        if m:
            out[norm(m.group(1))] = m.group(2).strip()
    return out


def veredito(valor):
    """('sim'|'nao'|'parcial'|None, justificativa)"""
    v = norm(valor)
    for palavra in ("sim", "nao", "parcial"):
        if v.startswith(palavra):
            return palavra, valor[len(palavra):].lstrip(" .,:;-–—")
    return None, valor


def confere_item(onde, rotulo, valor, exige_aspas):
    erros = []
    if valor is None:
        return [f"{onde}: falta '{rotulo}'"]
    v, just = veredito(valor)
    if v is None:
        erros.append(f"{onde}, {rotulo}: comece com sim, não ou parcial")
    if norm(just) in GENERICO or len(just.split()) < 3:
        erros.append(f"{onde}, {rotulo}: justificativa vazia ou genérica")
    elif exige_aspas and v == "sim" and not ASPAS.search(just):
        erros.append(f"{onde}, {rotulo}: 'sim' precisa citar o trecho entre aspas")
    return erros


def acha(it, rotulo):
    for k, v in it.items():
        if k.startswith(rotulo):
            return v
    return None


EXTRAS = ("mapa", "pendencias", "decisoes", "riscos", "approval risks", "checagens")
# A copy é entregue como do Thom: nada no Word pode mostrar bastidor (texto já sem acento).
BASTIDOR = re.compile(r"\(decisao|\b(?:do autor|by the author|author'?s|thom|skill|claude|(?<!editing )(?<!a )brief|planilha"
                      r"|spreadsheet|checage\w*|por decisao|decisao do|decided by)\b")
# Títulos aceitos em português, inglês e espanhol (já sem acento).
HOOK_SEC, CORPO_SEC = ("h1", "hook", "gancho"), ("corpo", "body", "cuerpo")
ALT_SEC = ("hooks alternativos", "alternative hooks", "ganchos alternativos")
EDICAO_SEC = ("briefing de edicao", "editing brief", "briefing de edicion")
GANCHO_VISUAL, VISUAIS = ("gancho visual", "visual hook"), ("visuais", "visuals", "visuales")
# Anúncio de texto se declara na linha do topo; todo o resto é vídeo.
TEXTO = re.compile(r"\b(?:anuncio de texto|text ad)\b")
# Na versão em outro idioma, nada de português: títulos, rótulos e instruções (texto já sem acento).
PORTUGUES = re.compile(r"^(?:## (?:corpo|pecas|hooks alternativos|briefing de edicao)\b|legenda:|botao:"
                       r"|texto na tela|visuais:|som:|aterrissagem:|palavras faladas|locucao)"
                       r"|\b(?:na tela|em velocidade|legendas da fala|com enfase)\b")
# Iguais em espanhol: só contam como português quando o anúncio não é em espanhol.
PORTUGUES_OU_ES = re.compile(r"^(?:titulo:|gancho visual:|ritmo:|referencia visual:)|\b(?:cerca de|por segundo)\b")
MAX_FRASES, MAX_PALAVRAS = 2, 20
FALANTE = re.compile(r"^[A-ZÀ-Ý0-9 ]{2,24}:\s*")
ALT = re.compile(r"^-\s*H\d+\s*:\s*[\"“]([^\"“”]+)[\"”]")


def tamanho_hook(nome, texto, traducao):
    texto = re.sub(r"\[[^\]]*\]|\([^)]*\)", " ", FALANTE.sub("", texto.strip())).strip()
    frases = [f for f in re.split(r"(?<=[.!?…])\s+", texto) if f.strip()]
    palavras = len(texto.split())
    erros = []
    if len(frases) > MAX_FRASES:
        erros.append(f"{nome}: {len(frases)} frases; o hook tem no máximo {MAX_FRASES} linhas. "
                     "O resto vai para o corpo")
    if not traducao and palavras > MAX_PALAVRAS:
        erros.append(f"{nome}: {palavras} palavras; o hook tem no máximo {MAX_PALAVRAS}")
    return erros


def primeira(sec, nomes):
    return next((sec[n] for n in nomes if n in sec), [])


def fala(pars):
    """Só o que é dito: sem o nome de quem fala nem as indicações entre parênteses ou colchetes."""
    return " ".join(re.sub(r"\[[^\]]*\]|\([^)]*\)", " ", FALANTE.sub("", p)) for p in pars)


def tem_item(linhas, nomes):
    """Há um item 'Nome: texto' preenchido na seção?"""
    for p in linhas:
        m = re.match(r"^-?\s*([^:]+):\s*(\S.*)$", p.strip())
        if m and norm(m.group(1)) in nomes:
            return True
    return False


def confere_copy(copy, checagens, idioma=None):
    """idioma: a sigla do nome do arquivo, ex. 'en' em '(EN)'; None ou 'pt' = versão em português."""
    erros = []
    traducao = "traducao para leitura" in norm(copy[:400])
    sec_copy = {norm(t): l for t, l in secoes(copy)}
    h1 = " ".join(paragrafos(primeira(sec_copy, HOOK_SEC)))
    if not h1:
        erros.append("a copy não tem a seção do hook ('## H1', ou '## Hook' em inglês)")
    else:
        erros += tamanho_hook("H1", h1, traducao)
    corpo = paragrafos(primeira(sec_copy, CORPO_SEC))
    if not corpo:
        erros.append("a copy não tem a seção do corpo ('## Corpo', ou '## Body' em inglês)")
    if idioma and idioma != "pt":
        for linha in copy.splitlines():
            achado = PORTUGUES.search(norm(linha)) or (idioma != "es" and PORTUGUES_OU_ES.search(norm(linha)))
            if achado:
                erros.append(f"a versão ({idioma.upper()}) fica toda nesse idioma: tire o português "
                             f"'{achado.group(0)}' da linha \"{linha.strip()[:80]}\"")
    for t in sec_copy:
        if t.startswith(EXTRAS):
            erros.append(f"o Word da copy tem só a copy e o briefing de edição: tire a seção '## {t}' (mapa e decisões são internos; "
                         "pendências vão no chat)")
    for linha in copy.splitlines():
        achado = BASTIDOR.search(norm(linha))
        if achado:
            erros.append(f"a copy é do Thom e não pode mostrar bastidor: tire '{achado.group(0)}' "
                         f"da linha \"{linha.strip()[:80]}\"")
    video = not TEXTO.search(norm(re.split(r"^## ", copy, maxsplit=1, flags=re.M)[0]))
    edicao = primeira(sec_copy, EDICAO_SEC)
    if video and not tem_item(edicao, GANCHO_VISUAL):
        erros.append("falta o briefing de edição ('## Briefing de edição', ou '## Editing brief' em inglês) com a "
                     "linha 'Gancho visual:' ('Visual hook:') preenchida")
    cta = paragrafos(sec_copy.get("cta", []))
    if not cta:
        erros.append("a copy não tem a seção '## CTA'")
    dito = fala([h1] + corpo + cta)
    alt = next((l for t, l in sec_copy.items() if t.startswith(ALT_SEC)), None)
    n_alt = 0
    if alt is not None:
        linhas_alt = [l.strip() for l in alt if l.strip().startswith("- ")]
        n_alt = len(linhas_alt)
        if n_alt == 0:
            erros.append("os hooks alternativos têm de vir um por linha, começando com '- '")
        for linha in linhas_alt:
            m = ALT.match(linha)
            if not m:
                erros.append(f"hook alternativo fora do formato '- H2: \"<hook>\" ...': {linha[:50]}")
            else:
                erros += tamanho_hook(linha.split(":")[0][2:].strip(), m.group(1), traducao)

    chk = secoes(checagens)
    if not chk:
        return erros + ["o arquivo de checagens está vazio"]
    por_titulo = {norm(t): l for t, l in chk}

    disputa = por_titulo.get("disputa do hook", [])
    candidatos = [l for l in disputa if l.strip().startswith("- ") and ASPAS.search(l)]
    if len(candidatos) < MIN_DISPUTA and not DECIDIDO.search(norm("\n".join(disputa))):
        erros.append(f"disputa do hook: {len(candidatos)} candidato(s); escreva pelo menos {MIN_DISPUTA}, ou a linha "
                     "'hook já decidido: <por quem e quando>'")

    hooks = [(t, l) for t, l in chk if norm(t).startswith("hook")]
    esperado = 1 + n_alt
    if len(hooks) != esperado:
        erros.append(f"checagens têm {len(hooks)} hook(s); a copy tem {esperado} (H1 + {n_alt} alternativos)")
    for titulo, linhas in hooks:
        it = itens(linhas)
        sims = 0
        for r in HOOK:
            valor = acha(it, r)
            erros += confere_item(titulo, r, valor, exige_aspas=True)
            if valor is not None and veredito(valor)[0] == "sim":
                sims += 1
            elif r in ("chamar atencao", "curiosidade") and valor is not None:
                erros.append(f"{titulo}: '{r}' tem de ser sim; todo hook prende rápido e abre curiosidade. "
                             "Reescreva o hook")
        valor = acha(it, "forca")
        erros += confere_item(titulo, "força", valor, exige_aspas=False)
        if valor is not None and veredito(valor)[0] != "sim":
            erros.append(f"{titulo}: 'força' tem de ser sim. Volte à disputa do hook")
        if video:
            valor = acha(it, "gancho visual")
            erros += confere_item(titulo, "gancho visual", valor, exige_aspas=False)
            if valor is not None and veredito(valor)[0] != "sim":
                erros.append(f"{titulo}: 'gancho visual' tem de ser sim em vídeo. Escreva o que aparece na tela")
        res = re.search(r"resultado:\s*(\d)\s*de\s*5", norm("\n".join(linhas)))
        if not res:
            erros.append(f"{titulo}: falta a linha 'Resultado: N de 5'")
        elif int(res.group(1)) != sims:
            erros.append(f"{titulo}: o resultado diz {res.group(1)} de 5, mas há {sims} 'sim'")
        elif sims < 3:
            erros.append(f"{titulo}: só {sims} de 5 elementos; hook que escala tem 3 ou mais. Reescreva o hook")

    pars = [(t, l) for t, l in chk if norm(t).startswith("corpo, paragrafo")]
    if len(pars) != len(corpo):
        erros.append(f"checagens têm {len(pars)} parágrafo(s) do corpo; a copy tem {len(corpo)}")
    novos, sem_apoio = {}, []
    for titulo, linhas in pars:
        it = itens(linhas)
        for r in CUB:
            erros += confere_item(titulo, r, acha(it, r), exige_aspas=True)
        novo = acha(it, "novo")
        if novo is None or len(novo.split()) < 3:
            erros.append(f"{titulo}: falta 'Novo' (em uma linha, o que só este parágrafo traz)")
        elif norm(novo).rstrip(".") in novos:
            erros.append(f"{titulo}: traz o mesmo que '{novos[norm(novo).rstrip('.')]}'. Repetição: junte ou corte um")
        else:
            novos[norm(novo).rstrip(".")] = titulo
        if video:
            valor = acha(it, SUSTENTA)
            erros += confere_item(titulo, "fala se sustenta sozinha", valor, exige_aspas=False)
            if valor is not None and veredito(valor)[0] != "sim":
                sem_apoio.append(titulo)
        ajuste = acha(it, "ajuste")
        if ajuste is None or len(ajuste.split()) < 2:
            erros.append(f"{titulo}: falta 'Ajuste' (o que mudou, ou 'nenhum, porque ...')")

    for bloco, rotulos in BLOCOS.items():
        linhas = por_titulo.get(bloco)
        if linhas is None:
            erros.append(f"falta a seção de checagem '## {bloco}'")
            continue
        it = itens(linhas)
        for r in rotulos:
            if (bloco, r) in SO_VIDEO and not video:
                continue
            valor = acha(it, r)
            erros += confere_item(bloco, r, valor, exige_aspas=(bloco, r) in CITAM)
            if (bloco, r) in OBRIGATORIOS and valor is not None and veredito(valor)[0] != "sim":
                erros.append(f"{bloco}: '{r}' tem de ser sim. Volte a essa parte da copy")

    if "cta" in por_titulo:
        it = itens(por_titulo["cta"])
        feitas = [r for r in FECHAMENTO if veredito(acha(it, r) or "")[0] == "sim"]
        if not traducao:
            longo = video and len(dito.split()) > PALAVRAS_VIDEO_LONGO
            if longo and len(feitas) < len(FECHAMENTO):
                faltam = ", ".join(r for r in FECHAMENTO if r not in feitas)
                erros.append(f"cta: vídeo de mais de 1 minuto pede o fechamento completo; falta: {faltam}")
            elif not feitas:
                erros.append("cta: o fechamento pede pelo menos um: " + ", ".join(FECHAMENTO))
        if video:
            valor = acha(it, SUSTENTA)
            erros += confere_item("cta", "fala se sustenta sozinha", valor, exige_aspas=False)
            if valor is not None and veredito(valor)[0] != "sim":
                sem_apoio.append("CTA")
    if sem_apoio and not tem_item(edicao, VISUAIS):
        erros.append("a fala não se sustenta sozinha em: " + ", ".join(sem_apoio)
                     + ". Falta a linha 'Visuais:' ('Visuals:') no briefing de edição")
    if "corpo inteiro" in por_titulo and corpo and not traducao:
        citada = re.search(r"[\"“]([^\"“”]+)[\"”]", acha(itens(por_titulo["corpo inteiro"]), "aterrissagem") or "")
        if citada and norm(citada.group(1)).rstrip(".…").replace("’", "'") not in norm(corpo[0]).replace("’", "'"):
            erros.append("corpo inteiro: a frase citada em 'aterrissagem' não está no primeiro parágrafo do corpo")
    if "auto-revisao" in por_titulo and not traducao and "?" in dito:
        if veredito(acha(itens(por_titulo["auto-revisao"]), "perguntas") or "")[0] == "nao":
            erros.append("auto-revisao: a copy tem pergunta e 'perguntas' diz não. Cite cada uma e diga por que fica")

    for bloco in LIVRES:
        linhas = por_titulo.get(bloco)
        if linhas is None:
            erros.append(f"falta a seção de checagem '## {bloco}'")
        elif not paragrafos(linhas):
            erros.append(f"a seção '## {bloco}' está vazia")
    return erros


def main():
    if len(sys.argv) == 3 and sys.argv[1] == "brief":
        erros = confere_brief(Path(sys.argv[2]).read_text(encoding="utf-8-sig"))
    elif len(sys.argv) == 4 and sys.argv[1] == "copy":
        sigla = re.search(r"\(([a-z]{2})\)$", norm(Path(sys.argv[2]).stem))
        erros = confere_copy(Path(sys.argv[2]).read_text(encoding="utf-8-sig"),
                             Path(sys.argv[3]).read_text(encoding="utf-8-sig"),
                             sigla.group(1) if sigla else None)
    else:
        sys.exit(__doc__)
    if erros:
        print("Falta passo. Faça o que falta e rode de novo:", *erros, sep="\n  ", file=sys.stderr)
        sys.exit(1)
    print("Tudo conferido.")


if __name__ == "__main__":
    main()
