# Ponte com a skill de pesquisa (spy)

> Contrato entre a skill `pesquisa-produto-automatica`, incluída em `pesquisa/` (cópia de `Oseias623/arquiteto-de-pesquisa`), e a escrita. A pesquisa entrega a planilha (etapa 1) e o brief (etapa 2); a escrita faz o anúncio (etapa 3). Toda dependência da skill de pesquisa fica **só neste arquivo**: quando ela mudar, é aqui que se revisa. Não edite nada em `pesquisa/`: as mudanças vêm do repositório original (seção 6).

**Versão auditada:** `41b289c`

(Esta linha é a única referência de versão. O script de auditoria lê o commit daqui.)

---

## 1. Decisões do autor

### Pré-condição para escrever

Conceito (ideia central), formato e produção precisam ser escolhas do autor. Procure a decisão, nesta ordem, em:

1. o pedido atual do Thom
2. o brief
3. os registros autorais da planilha: bloco `author_decisions` da aba `F - Big ideas + lacuna` (vale quando tem status `confirmed_by_author` e origem identificada) e a coluna *Sua escolha* da aba `0 - Comece aqui`

Uma decisão encontrada em qualquer uma dessas fontes basta; não pergunte de novo. Campo vazio em outra fonte não é conflito. Duas escolhas diferentes para o mesmo anúncio são conflito: pergunte só sobre ele.

Valem como **pendente** (não completam decisão), sem diferença entre maiúsculas e minúsculas: "To be defined", "TBD", "a definir", "pendente", "pending", "unknown", "desconhecido", "n/v", "n/a", "none", "null", vazio.

Se conceito, formato ou produção estiverem pendentes, pergunte ao Thom só o que falta, do jeito descrito em **Decisões do autor** no `SKILL.md` desta skill: uma pergunta por vez, com opinião e variações a cada resposta, sem escolher por ele.

### Quem aparece ou fala

O brief separa **público** (para quem o anúncio fala) de **avatar de produção** (quem aparece ou fala no anúncio).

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

## 2. Brief → escrita

O brief vem em inglês, no modelo Psychology → Production → CTA.

| Pergunta do brief | Vira na escrita | Usado em |
|---|---|---|
| Who is this ad speaking to? | Público / segmentação | Hook (segmentação), body (identificação) |
| What level of awareness...? | Nível de consciência | Ordem dos blocos do body |
| What is the central idea...? | Big Idea (decisão do autor) | Mapa da copy |
| What evidence led me to this idea? | Contexto da ideia | Body (ver claims abaixo) |
| What objection or belief must this ad address? | Objeção / crença | Quebra de crença, objeção |
| Which product claims can we support...? | Lista fechada do que se pode afirmar sobre o produto | Hook, body, CTA |
| What avatar will I use? | Quem aparece ou fala | Seção 1 e regras de UGC em `estrutura-body.md` |
| What format will I use? | Formato criativo (decisão do autor) | Escolha dos blocos e duração |
| Which visual reference...? | Ritmo, gancho visual, texto na tela | Hook visual |
| What exactly are we testing...? | Variável do teste | Hooks alternativos (ver SKILL.md) |
| Which advertorial or landing page...? | Destino | CTA |

### Claims (afirmações sobre o produto)

A força da promessa é decisão do Thom (seção **Promessa e risco de reprovação** do `SKILL.md`). Os estados que a pesquisa dá aos claims ("blocked", "pending", "gate") viram só informação de origem:

| Origem | Na escrita |
|---|---|
| Prova revisada (estudo, laudo, documento) | Pode citar a prova |
| Só a marca diz (página oficial, rótulo) | Pode prometer; não cite estudo ou número que não existe |
| Sem fonte | Pode prometer se o Thom quiser; diga isso em Decisões |

No brief (etapa 2), ao responder "Which product claims can we support", comece pela promessa principal que o Thom escolheu (decisão **Promessa** do `SKILL.md`) e depois as outras possíveis, cada uma com a origem e o risco de reprovação (`reprovacao.md`). No brief entram no máximo 3 outras; o resto vai para o anexo (**Tamanho do brief** no `SKILL.md`). Não use "blocked" nem crie "Do not say" por conta própria: recomendação de cuidado vai como risco, com a versão mais segura.

"FACT" pode ser fato **sobre uma declaração**. "FACT: a página afirma que conserva por 8 horas" prova que a marca disse isso, não que conserva. O mesmo vale para frases do público.

### Restrições

Valem as restrições que o Thom der, no pedido ou escritas por ele no brief e na planilha. Elas valem para a peça inteira: hooks alternativos, título, legenda, texto na tela e CTA, sem contorno por sinônimo, pergunta retórica ou insinuação. Restrições que a pesquisa sugeriu sozinha são recomendação: viram risco em Pendências, não proibição.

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
| `F - Big ideas + lacuna` | Ler por bloco (seção 1): `author_decisions`, `hypotheses` e `decisoes` têm pesos diferentes |

**Gancho falado, gancho visual e legenda são coisas diferentes.** Nas referências, o H1 é a primeira frase falada; o texto na tela e a primeira linha da legenda são outras peças. Legenda repetida em vários anúncios não mostra que o gancho falado se repete.

**Sofisticação do mercado:** alta = o público já ouviu as promessas comuns, então o body se apoia no mecanismo ou no diferencial; baixa = a promessa direta funciona.

Se uma aba não existir ou mudar de nome, mapeie pelo sentido e registre em **Decisões** na entrega.

---

## 4. Idioma

A copy sai no idioma, nesta ordem:

1. pedido explícito do Thom
2. idioma definido para o anúncio na pesquisa ou no brief
3. se houver ambiguidade (ex.: mercado bilíngue), pergunte

O idioma do brief (em geral inglês) e o país, sozinhos, não definem o idioma da copy. Mapa da copy, pendências e decisões saem em português. As regras de corte da revisão valem pelo sentido no idioma da copy.

---

## 5. Destino e afiliado

- Destino = resposta do brief em "Which advertorial or landing page...".
- Se o destino for um advertorial da etapa 2b, o CTA promete o que o advertorial entrega (mesma ideia central).
- Se o modelo de venda for afiliado, lembre em Pendências que pode haver divulgação obrigatória (ex.: FTC nos EUA). Só inclua no texto se o Thom pedir.

---

## 6. Atualização e auditoria da skill de pesquisa

Em toda execução, antes de qualquer etapa, rode na pasta desta skill (`python3` fora do Windows):

```
python scripts/atualizar_pesquisa.py
```

`pesquisa/` é um `git subtree` do repositório original. O script busca a versão atual dele; se houver novidade e este repositório não tiver alteração pendente, junta as mudanças em `pesquisa/` com um commit local. Com alteração pendente ou conflito, não muda nada e sai com erro. Depois chama a auditoria. Ele não faz `git push`.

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

**Entrega.** Na pasta aberta na conversa, em `<produto>/`, ficam a planilha final e os arquivos Word do brief e da copy (seção **Entrega** do `SKILL.md`). O `.md` do brief, as fontes dos Word, vídeos, áudios e prints ficam só em `~/pesquisas/<produto>/`. Drive só quando ele pedir: nesse caso, ignore a etapa de Google Doc do `brief.md` e suba os mesmos arquivos Word.
