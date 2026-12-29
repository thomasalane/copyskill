# Ponte com a skill de pesquisa (spy)

> Contrato entre a skill `pesquisa-produto-automatica`, incluída em `pesquisa/`, e a escrita. A pesquisa entrega a planilha (etapa 1); a partir dela saem o brief geral do produto (etapa 2) e, para cada copy, o mini brief e o anúncio (etapa 3). Toda dependência da skill de pesquisa fica **só neste arquivo**: quando ela mudar, é aqui que se revisa. Não edite nada em `pesquisa/`: as novidades do original só entram quando o Thom pedir (seção 6).

**Versão auditada:** `41b289c`

(Esta linha é a única referência de versão. O script de auditoria lê o commit daqui.)

---

## 1. Decisões do autor

### Pré-condição para escrever

Big idea, formato e produção precisam ser escolhas do autor. (Na planilha e em arquivos antigos, a big idea pode aparecer como "conceito" ou "ideia central".) Procure a decisão, nesta ordem, em:

1. o pedido atual do Thom
2. o mini brief aprovado da copy (`~/pesquisas/<produto>/copies/`), ou um brief antigo feito para uma copy só
3. os registros autorais da planilha: bloco `author_decisions` da aba `F - Big ideas + lacuna` (vale quando tem status `confirmed_by_author` e origem identificada) e a coluna *Sua escolha* da aba `0 - Comece aqui`

Uma decisão encontrada em qualquer uma dessas fontes basta; não pergunte de novo. Campo vazio em outra fonte não é conflito. Duas escolhas diferentes para o mesmo anúncio são conflito: pergunte só sobre ele.

Valem como **pendente** (não completam decisão), sem diferença entre maiúsculas e minúsculas: "To be defined", "TBD", "a definir", "pendente", "pending", "unknown", "desconhecido", "n/v", "n/a", "none", "null", vazio.

Se big idea, formato ou produção estiverem pendentes, pergunte ao Thom só o que falta, do jeito descrito em **Escolhas de cada copy** no `SKILL.md` desta skill: uma pergunta por vez, com opinião e variações a cada resposta, sem escolher por ele.

### Quem aparece ou fala

O brief geral traz o **público** (para quem o anúncio fala); o mini brief traz o **avatar de produção** (quem aparece ou fala no anúncio).

| Situação | Comportamento |
|---|---|
| Texto sem personagem, foto do produto, demonstração só com mãos | Escreva |
| UGC, narrador ou depoimento sem definição de quem fala ou relata | Pergunte |
| Produção escolhida, detalhe secundário ausente (cenário, figurino) | Escreva e marque `[FALTA: ...]` |

### O que não é decisão

| Origem | Tratamento |
|---|---|
| Bloco `hypotheses` da aba F, rotas sugeridas da aba 0, "INTERPRETATION" e "HYPOTHESIS" do brief | Sugestão: orienta o raciocínio, nunca vira fato na copy. Hipótese com status bloqueado não é usada |
| Bloco `decisoes` da aba F (diagnóstico legado) | Não é escolha do autor |
| *Sua escolha* preenchida numa rota | Vale pelo que o Thom escreveu. Escolher a ideia de uma rota não aprova o formato ou o destino sugeridos nela |

---

## 2. Brief geral e mini brief → escrita

O modelo `references/brief.md` da pesquisa é um brief por anúncio. Aqui ele se divide em dois (seções **Brief geral do produto** e **Mini brief** do `SKILL.md`): o que vale para o produto todo vai para o brief geral, em Word, no idioma do anúncio; o que é de uma copy vai para o mini brief, no chat. As regras de escrita de `brief.md` (fatos com link, FATO × INTERPRETAÇÃO × HIPÓTESE, "To be defined", nada inventado) valem para os dois.

| Pergunta do modelo da pesquisa | Onde fica | Vira na escrita | Usado em |
|---|---|---|---|
| Who is this ad speaking to? | Brief geral ("Who are we speaking to?") | Público / segmentação | Hook (segmentação), body (identificação) |
| What level of awareness...? | Brief geral (com a sofisticação) | Nível de consciência | Ordem dos blocos do body |
| What evidence led me to this idea? | Brief geral (evidências do mercado) e mini brief (por que esta ideia vale testar) | Contexto | Body (ver claims abaixo) |
| What objection or belief must this ad address? | Brief geral | Objeção / crença | Quebra de crença, objeção |
| Which product claims can we support...? | Brief geral (todas); mini brief (a principal da copy) | Lista fechada do que se pode afirmar sobre o produto | Hook, body, CTA |
| Which advertorial or landing page...? | Brief geral | Destino | CTA |
| What is the central idea...? | Mini brief | Big idea (decisão do autor; definição e teste no `SKILL.md`) | Mapa da copy |
| What avatar will I use? | Mini brief | Quem aparece ou fala | Seção 1 e regras de UGC em `estrutura-body.md` |
| What format will I use? | Mini brief | Formato criativo (decisão do autor) | Escolha dos blocos e duração |
| Which visual reference...? | Mini brief | Ritmo, gancho visual, texto na tela | Briefing de edição (`briefing-de-edicao.md`) |
| What exactly are we testing...? | Mini brief | Variável do teste | Hooks alternativos, quando pedidos (ver SKILL.md) |

### Claims (afirmações sobre o produto)

A força da promessa é decisão do Thom (seção **Promessa e risco de reprovação** do `SKILL.md`). Os estados que a pesquisa dá aos claims ("blocked", "pending", "gate") viram só informação de origem:

| Origem | Na escrita |
|---|---|
| Prova revisada (estudo, laudo, documento) | Pode citar a prova |
| Só a marca diz (página oficial, rótulo) | Pode prometer; não cite estudo ou número que não existe |
| Sem fonte | Pode prometer se o Thom quiser; diga isso em Decisões |

No brief geral, "Which product claims can we support" lista todas as promessas possíveis, cada uma com a origem e o risco de reprovação (`reprovacao.md`), sem escolher uma. A principal de cada copy é escolhida na decisão **Promessa** e vai no mini brief. Não use "blocked" nem crie "Do not say" por conta própria: recomendação de cuidado vai como risco, com a versão mais segura.

"FACT" pode ser fato **sobre uma declaração**. "FACT: a página afirma que conserva por 8 horas" prova que a marca disse isso, não que conserva. O mesmo vale para frases do público.

### Restrições

Valem as restrições que o Thom der, no pedido, no mini brief, nas revisões dele ou escritas por ele no brief e na planilha. Elas valem para a peça inteira: hooks alternativos, título, legenda, briefing de edição e CTA, sem contorno por sinônimo, pergunta retórica ou insinuação. Restrições que a pesquisa sugeriu sozinha são recomendação: viram risco em Pendências, não proibição.

---

## 3. Planilha → escrita

| Aba da planilha | Uso na escrita |
|---|---|
| `Produto [nome]` | Declaração oficial literal, modo de uso, preço visto (claims seguem a seção 2) |
| `Voz do cliente` | Linguagem literal do público. **Genérico** = fala sobre a situação ou categoria; **Marca** = fala sobre o produto. Nenhuma das duas vira depoimento de cliente sem autorização |
| `Públicos e consciência` | Desejos, crenças, soluções já tentadas, inimigo comum, sofisticação |
| `Termos do nicho` | Candidatos a nome chiclete (expressões que o próprio público usa) |
| `Banco de ganchos`, `Transcrições` (colunas "O que modelar" e "Não transportar"), `A - Anúncios de referência` | Referência de estrutura e ritmo. Adapte a estrutura; nunca copie a frase de outra marca |
| `Oferta e destino` | Oferta, preço, garantia e destino **do produto anunciado** (a linha 1); as linhas dos concorrentes são só referência |
| `IA e o que travou` | Limites: se a página do produto não foi lida, avise que as promessas sobre o produto ficam sem fonte da marca |
| `Fora do nicho e países` | Só se o autor escolheu usar. Transporta estrutura de demonstração, jeito de apresentar prova ou ideia visual; a evidência de outro produto não vale para o produto anunciado |
| `F - Big ideas + lacuna` | Ler por bloco (seção 1): `author_decisions`, `hypotheses` e `decisoes` têm pesos diferentes. As ideias da aba são ponto de partida; a big idea do anúncio segue a definição do `SKILL.md` |

**Gancho falado, gancho visual e legenda são coisas diferentes.** Nas referências, o H1 é a primeira frase falada; o texto na tela e a primeira linha da legenda são outras peças. Legenda repetida em vários anúncios não mostra que o gancho falado se repete.

**Sofisticação do mercado:** alta = o público já ouviu as promessas comuns, então o body se apoia no mecanismo ou no diferencial; baixa = a promessa direta funciona.

Se uma aba não existir ou mudar de nome, mapeie pelo sentido e registre em **Decisões**, no arquivo de checagens.

---

## 4. Idioma

A copy sai no idioma, nesta ordem:

1. pedido explícito do Thom
2. idioma definido para o anúncio na pesquisa ou no brief
3. se houver ambiguidade (ex.: mercado bilíngue), pergunte

O idioma do brief (em geral inglês) e o país, sozinhos, não definem o idioma da copy. Mapa da copy, pendências e decisões saem em português. As regras de corte da revisão valem pelo sentido no idioma da copy.

---

## 5. Destino e afiliado

- Destino = resposta do brief geral em "Which advertorial or landing page...", a menos que o mini brief da copy defina outro.
- Se o destino for um advertorial da etapa 2b, o CTA promete o que o advertorial entrega (mesma big idea).
- Se o modelo de venda for afiliado, lembre em Pendências que pode haver divulgação obrigatória (ex.: FTC nos EUA). Só inclua no texto se o Thom pedir.

---

## 6. Atualização e auditoria da skill de pesquisa

Só quando o Thom pedir (seção **Atualização da pesquisa** do `SKILL.md`). Primeiro mostre o que há de novo, sem trazer nada (`python3` fora do Windows):

```
python scripts/auditar_spy.py --remoto
```

Explique em linguagem simples e, só com o OK dele, traga:

```
python scripts/atualizar_pesquisa.py
```

Se uma novidade conflitar com o nosso processo (brief geral, mini brief, regras da copy, travas), vale o nosso: ajuste só esta ponte.

`pesquisa/` é um `git subtree` do repositório original. O `atualizar_pesquisa.py` busca a versão atual dele; se houver novidade e este repositório não tiver alteração pendente, junta as mudanças em `pesquisa/` com um commit local. Com alteração pendente ou conflito, não muda nada e sai com erro. Depois chama a auditoria. Ele não faz `git push`.

A auditoria (`scripts/auditar_spy.py`, que também roda sozinha) só lê: compara a versão auditada (acima) com a que está em `pesquisa/`, lista arquivos alterados, novos, removidos e renomeados na skill de pesquisa e nos papéis dela, e aponta a seção desta ponte afetada. Não altera nada e não aprova nada.

Saídas: 0 = em dia e sem mudanças a revisar; 1 = há mudanças a revisar; 2 = erro. Erro **não** significa "sem mudanças".

| Arquivo que mudou | O que conferir | Seção daqui |
|---|---|---|
| `references/brief.md` | Perguntas, ordem, idioma | 2, 4 |
| `references/research-observations.md`, `references/ux-brief-externo.md`, `scripts/human_delivery.py` | Decisões do autor e condições do brief executável | 1 |
| `references/regras.md`, `references/breakthrough.md`, `scripts/breakthrough.py`, `references/advertorial.md` | Estados dos claims, frases do público, depoimento | 2 e regra de sustentação em `estrutura-body.md` |
| `references/planilha.md`, `scripts/montar_planilha.py` | Abas, colunas, blocos de autoria | 3 |
| `scripts/research_observations.py` | Classificação das observações | 1, 3 |
| `scripts/ganchos_falados.py`, `scripts/banco_ganchos.py`, `scripts/transcrever.py` | Origem e confiabilidade dos ganchos | 3 |
| `.claude/agents/*.md` (sintetizador, transcritor, classificador) | O que cada aba passa a conter | 3 |
| `SKILL.md` da pesquisa | Caminhos, papéis, uso do navegador e o que ela espera da etapa 3 (hoje: "5–6 ganchos + 1 body"); se passou a escrever hook, body ou CTA | 7 e SKILL.md desta skill |
| Qualquer outro | Ler e decidir se afeta a integração | — |

Só troque a **Versão auditada** depois de conferir as mudanças relevantes.

---

## 7. Rodar a pesquisa a partir de qualquer pasta

O roteiro da pesquisa supõe o agente aberto dentro do repositório dela. Aqui ele roda de qualquer pasta, com estas trocas. `<skill>` é a pasta desta skill.

| No roteiro aparece | Use |
|---|---|
| `scripts/...` e `references/...` | `<skill>/pesquisa/.claude/skills/pesquisa-produto-automatica/...` |
| `.claude/...` | `<skill>/pesquisa/.claude/...` |
| `scripts/verificar_ambiente.sh`, `scripts/sincronizar.sh`, `AGENTS.md`, `.env`, "raiz do repositório" | `<skill>/pesquisa/...` |
| `pesquisas/[produto]/` | `~/pesquisas/<produto>/` |

- Use caminhos completos e entre aspas em todo comando. `<produto>` é curto, minúsculo, sem espaço e sem acento.
- Crie as subpastas antes (`videos`, `transcricoes`, `voz-cliente/brutos`, `prints`): o `transcrever.py` falha se a pasta de `--saida` não existir.
- No Windows, rode pelo Bash os comandos com `*` (ex.: `brutos/*.jsonl` no `contar.py`): o PowerShell não expande o `*`.
- Dados da pesquisa ficam em `~/pesquisas/`, nunca na pasta desta skill, que é um repositório público. O `.env` é ignorado pelo Git.

**Trabalhadores.** Os papéis (`varredor-meta`, `coletor-voz-cliente` e os outros) estão em `<skill>/pesquisa/.claude/agents/<nome>.md`. Fora do repositório eles não existem como subagentes com nome: abra um subagente comum para cada um e mande no prompt o caminho do arquivo do papel, o de `references/regras.md`, a tabela acima já com os caminhos completos e a pasta de saída. Se não puder usar subagentes, faça os papéis você mesmo, em sequência.

**Navegador.** Use o MCP `playwright-pesquisa` (ferramentas `mcp__playwright-pesquisa__*`), cujo perfil tem Facebook, Reddit e TikTok logados. Não use outro Playwright: o perfil é diferente e está sem login. O perfil abre uma vez só, então Reddit, TikTok e páginas de oferta rodam em série, no mesmo trabalhador. Ignore `overclock_browser_act`, `pane_spawn` e `handoff_submit`, que são do Overclock. Se o perfil estiver em uso ou deslogado, avise o Thom.

**Entrega.** Na pasta aberta na conversa, em `<produto>/`, ficam a planilha final e os arquivos Word do brief geral e das copies (seção **Entrega** do `SKILL.md`). O `.md` do brief, as fontes dos Word, os arquivos de cada copy (`copies/`, com mini brief e revisões), vídeos, áudios e prints ficam só em `~/pesquisas/<produto>/`. Drive só quando ele pedir: nesse caso, ignore a etapa de Google Doc do `brief.md` e suba os mesmos arquivos Word.
