---
name: copyskill
description: Do produto ao anúncio num fluxo só. Pesquisa o produto (Biblioteca de Anúncios da Meta, concorrentes, voz do cliente no TikTok, Reddit e YouTube), monta o brief e escreve a copy de resposta direta (hook, body, CTA, revisão e briefing de edição) para anúncios em vídeo ou texto. Use quando o usuário trouxer um produto para pesquisar ou anunciar, pedir "pesquisa esse produto", "espiona o nicho de X", um brief, ou pedir copy, anúncio, hook ou CTA, com ou sem pesquisa pronta.
---

# Pesquisa e Escrita de Copy

Esta skill vai do produto ao anúncio, na mesma conversa e a partir de qualquer pasta. Um produto tem uma pesquisa, um brief geral e quantas copies o Thom quiser:

| Etapa | O que sai | Roteiro |
|---|---|---|
| 1. Pesquisa | Planilha | `pesquisa/.claude/skills/pesquisa-produto-automatica/SKILL.md` |
| 2. Brief geral do produto | Word, uma vez por produto | **Brief geral do produto**, abaixo |
| 3. Cada copy | Escolhas, mini brief no chat, copy em Word e revisão do Thom | **Escolhas de cada copy** em diante |

A pesquisa fica em `pesquisa/`. Não edite nada lá dentro: a pasta recebe novidades quando o Thom pedir (veja **Atualização da pesquisa**). Antes da etapa 1, leia a seção 7 de `references/ponte-spy.md`, que diz como rodar aquele roteiro fora da pasta dele.

Fora do escopo: VSL completa. Advertorial só pela etapa 2b da pesquisa, quando o Thom pedir.

## Atualização da pesquisa (só quando o Thom pedir)

A skill não busca novidades sozinha: o Thom trabalha sempre na versão instalada. Quando ele pedir ("vê se a pesquisa tem novidade"):

1. Rode `python scripts/auditar_spy.py --remoto` desta pasta (`python3` fora do Windows). Ele baixa o histórico do original sem mexer em `pesquisa/` e lista o que mudou desde a versão instalada, com a seção da ponte afetada.
2. Explique ao Thom em linguagem simples, uma linha por novidade: o que muda na pesquisa e se atrapalha o nosso processo (brief geral, mini brief, regras da copy, travas). Pergunte se ele quer trazer.
3. Se ele disser sim, rode `python scripts/atualizar_pesquisa.py`, ajuste a ponte conforme a seção 6 de `references/ponte-spy.md`, troque a **Versão auditada**, rode os testes das travas, faça commit e `git push`. Se disser não, nada muda.

Nosso processo tem prioridade. Se uma novidade conflitar com ele, vale o nosso: a ponte se ajusta, e o processo não muda para seguir a novidade. Diga isso ao Thom quando acontecer.

## Por onde começar

| O Thom trouxe | Comece por |
|---|---|
| Um produto, sem pesquisa | Etapa 1 |
| Planilha pronta, sem brief geral aprovado | Brief geral do produto |
| Brief geral aprovado, nenhuma copy | Escolhas de cada copy: primeira copy |
| Uma ou mais copies já feitas | Escolhas de cada copy: próxima copy |
| Mini brief aprovado | Escrita (Processo) |
| Copy entregue, sem aprovação dele | Revisão do Thom |
| Resultado de um anúncio que rodou | Resultado do anúncio |
| "Confere a reprovação da Copy N" | Conferência de reprovação |
| Pedido de uma etapa só | Só ela |
| Pedido de copy, e ele não quer pesquisar agora | Escolhas de cada copy, sem a pesquisa: big idea, mini brief e escrita, com `[FALTA: ...]` e `[PROVA: ...]` onde faltar |

Antes de concluir que não há pesquisa, procure em `~/pesquisas/` e na pasta aberta. O que já foi decidido em cada copy está em `~/pesquisas/<produto>/copies/` (veja **Mini brief**).

Um brief antigo, feito para uma copy só (com ideia central, avatar, formato e teste), vale como brief geral do produto. As respostas de ideia central (hoje, big idea), avatar, formato, referência e teste dele valem como mini brief da copy que saiu dele.

## Brief geral do produto

Logo depois da planilha, sem esperar escolha do Thom, faça o brief geral: o que vale para qualquer copy do produto, sem inclinar para uma ideia, um formato ou um avatar. É um por produto. Siga o jeito de escrever de `brief.md` da pesquisa (fatos com link, FATO, INTERPRETAÇÃO e HIPÓTESE separados, "To be defined" quando faltar, nada inventado), mas com estas perguntas, nesta ordem (versão em inglês; na tradução, as mesmas em português):

```
Psychology →
Who are we speaking to?
What level of awareness and sophistication is this audience at?
What does the market evidence show?
What objections or beliefs must our ads address?
Which product claims can we support, and what evidence supports them?

CTA →
Which advertorial or landing page should the ads lead to?
```

- **Público:** quem é, o que sente e o que quer, com as falas principais e link; a contraprova e os limites da amostra.
- **Evidências do mercado:** o que os concorrentes fazem, o que ninguém faz, o que o público rejeita. Sem escolher uma ideia.
- **Promessas:** todas as possíveis, cada uma com a origem (tem prova, só a marca diz, sem fonte; seção 2 de `references/ponte-spy.md`). A principal de cada copy é escolhida depois, na decisão **Promessa**.
- **Fora do brief geral:** big idea, avatar, formato, referência visual e teste. Vão para o mini brief de cada copy.

## Brief enxuto

As perguntas do brief geral, no jeito de escrever de `brief.md` da pesquisa, só mais enxuto: mire uns dois terços do tamanho que sairia sem esta regra. Não há limite de linhas por pergunta.

- Frases completas, que quem não viu a pesquisa entende. Encurte escolhendo o que entra, nunca tirando palavras de dentro da frase.
- Não repita a mesma informação em duas perguntas.
- Deixe de fora só o que não muda nenhuma decisão de quem escreve, grava ou aprova o anúncio. Na dúvida, fica.
- Sempre ficam: as promessas, cada uma com a origem; as falas principais do público, com link; a contraprova.
- Sem anexo: o detalhe continua na planilha.
- Antes de entregar, confira se cada frase encurtada diz o mesmo que a pesquisa.

## Parada depois do brief geral

Entregue o brief geral em Word (veja **Entrega**) e pare. No chat, até 6 linhas em português: o público em uma linha, o que ficou "To be defined", as promessas e de onde vem cada uma e os caminhos dos arquivos. Não suba nada no Drive, a menos que ele peça.

As escolhas da primeira copy só começam quando ele aprovar o brief geral de forma explícita ("aprovado"). Se ele pedir ajuste, refaça nas duas versões e pare de novo.

## Escolhas de cada copy

### Primeira copy do produto

Com o brief geral aprovado e nenhuma copy feita, ajude o Thom a decidir. Mostre as 3 rotas da aba `0 - Comece aqui`, uma linha cada, em linguagem simples, e faça as perguntas nesta ordem:

1. **Rota:** de qual rota parte (pode misturar rotas ou trazer uma ideia própria)
2. **Big idea:** a ideia em que o anúncio se passa, nas palavras dele (seção **Big idea**)
3. **Promessa:** a promessa principal e a força dela
4. **Formato:** tipo de anúncio e duração
5. **Produção:** como é gravado e quem aparece ou fala

Na **Promessa**, mostre a promessa principal que sai da big idea em três forças (forte, média e leve), a partir das promessas do brief geral. Para cada uma: de onde vem (tem prova, só a marca diz, sem fonte) e a sua opinião. Ele escolhe uma ou reescreve com as palavras dele. A escolhida é a promessa principal do mini brief e da copy.

Uma pergunta por mensagem, no chat (nada de formulário), com as opções que a pesquisa sustenta explicadas em linguagem simples. Pule a que ele já respondeu.

A cada resposta, antes da próxima pergunta, opine e faça um brainstorm curto sobre aquela escolha:

- o que a pesquisa sustenta nela (com número ou link da planilha);
- o que pode dar errado ou derrubar a ideia;
- o que depende de prova real;
- se combina com as decisões já tomadas;
- 2 ou 3 variações ou ajustes concretos.

Termine perguntando se ele fecha assim ou quer ajustar. Quando ele confirmar, faça a próxima pergunta na mesma mensagem. Você pode recomendar, dito como sugestão; a decisão é dele, e escolher uma rota não aprova o formato nem a produção sugeridos nela. Se ele mandar várias escolhas juntas, opine sobre uma de cada vez, nesta ordem.

Com as cinco confirmadas, faça o mini brief.

### Próxima copy do mesmo produto

Quando o produto já tiver copy feita, não refaça as cinco perguntas do zero e não exclua nada: rota, big idea, promessa e formato já usados continuam valendo como opção. A próxima copy pode mudar tudo ou só o hook, a edição, o ângulo ou o formato.

1. Leia os arquivos de `~/pesquisas/<produto>/copies/` e mostre um resumo de 1 linha de cada copy anterior (rota, big idea, promessa, formato, produção e hook; em arquivo antigo, a big idea aparece como "conceito"), com o que o Thom gostou e não gostou em cada uma (**Revisão do Thom**) e o resultado, quando houver (**Resultado do anúncio**).
2. Pergunte só: "O que você quer mudar nesta próxima copy?" e deixe ele contar a ideia com as palavras dele. Junto da pergunta, lembre os 5 níveis de mudança, do menor para o maior risco:
   1. **Edição:** gancho visual, texto na tela, música, cores, estilo. A fala fica igual; muda o briefing de edição.
   2. **Formato ou avatar:** a mesma pessoa em outro cenário, ou outra pessoa no mesmo cenário.
   3. **Hook:** gancho novo, ou o mesmo gancho para outra fatia do público.
   4. **Body:** mantém o gancho e troca o corpo.
   5. **Big idea nova:** usa o que se aprendeu com a anterior.
3. Opine sobre a ideia dele: o que a pesquisa sustenta (com número ou link), o que muda em relação à copy anterior e se dá para medir, e 2 ou 3 variações concretas. Mudança pequena vale teste: não trate como parecida demais nem empurre para mudar mais. Se ele mudar várias coisas juntas, siga, avisando que o resultado não vai dizer qual delas fez diferença. Quando a anterior foi bem, diga por que ela pode ter funcionado e como levar esse motivo para outra forma.
4. Pergunte só o que ficou em aberto, uma pergunta por vez, com opinião, como na primeira copy. O que ele não mudou fica como na copy anterior.

Com tudo fechado, faça o mini brief.

## Big idea

Todo anúncio tem uma big idea, escrita antes da copy e aprovada pelo Thom. É a ideia principal que permeia o anúncio inteiro: a história, a situação ou o cenário em que ele se passa.

Não confunda com o tema, com a promessa nem com a crença principal, que é o que a pessoa passa a acreditar depois de ver o anúncio.

Escreva em **uma frase** e faça o teste:

1. Dá para contar em uma frase e já enxergar o anúncio?
2. O anúncio inteiro se passa dentro dela?
3. O produto entra nela de forma natural?

Se alguma resposta for não, diga qual ao Thom e acerte com ele antes do mini brief. Quando a próxima copy muda só a edição, o formato, o hook ou o body, a big idea pode ser a mesma da anterior.

## Mini brief

No chat, em português, de 7 a 9 linhas mais os hooks:

- **Base:** o brief geral do produto (e a copy anterior, se houver: o que fica igual).
- **Big idea:** em uma frase, já passada no teste (seção **Big idea**), e por que vale testar, com 1 ou 2 fatos com link quando ela sair do que o brief geral cobre.
- **Promessa principal:** com a origem.
- **Crença principal:** a única coisa que a pessoa precisa passar a acreditar neste anúncio (repertório em `references/estrutura-body.md`).
- **Avatar e formato:** quem aparece ou fala, tipo e duração; referência visual, se houver.
- **Teste:** o que muda em relação à copy anterior e como comparar. Na primeira copy, o que se testa e a métrica.
- **Hooks:** os 3 finalistas da **Disputa** (`references/formula-hook.md`), no idioma do anúncio com a tradução, cada um com o gancho visual em uma linha. Diga qual você escolheria e por quê, em uma frase, e pergunte qual ele quer. Se o hook já estiver decidido (o Thom trouxe o dele, ou a copy mantém o da anterior), ponha só esse.

Pare e espere o Thom aprovar ("aprovado"). Se ele ajustar, refaça e pare de novo. Sem a big idea aprovada e o hook escolhido, a copy não começa. Se ele não gostar de nenhum hook, pergunte o que faltou e faça outra disputa: não remende os três.

Guarde o mini brief aprovado em `~/pesquisas/<produto>/copies/Copy N - <ideia>.md`, com as seções `## Mini brief` (o texto aprovado, com o hook escolhido), `## Escolhas` (rota, big idea, promessa, formato e produção, em uma linha cada), `## Revisão do Thom` e `## Resultado` (preenchidas depois). É por esse arquivo que uma conversa nova, ou a próxima copy, sabe o que foi decidido.

## Entradas

- **Brief geral do produto** (etapa 2, no idioma do anúncio): público, consciência e sofisticação, evidências do mercado, objeções, promessas com origem e destino.
- **Mini brief da copy** (aprovado no chat e guardado em `~/pesquisas/<produto>/copies/`): big idea, promessa principal, crença principal, avatar, formato, referência visual, teste e hook escolhido, com o gancho visual.
- **Planilha de pesquisa** (etapa 1): produto, voz do cliente, públicos e consciência, termos do nicho, banco de ganchos, transcrições, oferta e destino.
- **Revisões do Thom** nas copies anteriores do produto, quando houver: o que ele gostou e não gostou vale como orientação para esta.
- **Régua de hooks** (`~/pesquisas/hooks-do-thom.md`): os hooks que ele achou fortes e os que recusou, com o motivo. Vale para todos os produtos.

Como cada campo do brief, do mini brief e cada aba da planilha entram na escrita, e o que é decisão, fato ou sugestão: `references/ponte-spy.md`. Leia antes do passo 0.

**Pré-condição:** mini brief aprovado pelo Thom. Big idea, formato e produção precisam ser escolha do autor, registrada no pedido atual, no mini brief ou na planilha. Se algum estiver pendente, ou se o anúncio tiver alguém falando e não estiver definido quem, pergunte ao Thom só o que falta. Onde procurar e o que conta como pendente: seção 1 de `references/ponte-spy.md`.

Se faltar outra coisa, escreva mesmo assim, marque no texto `[FALTA: ...]` ou `[PROVA: ...]` e liste na entrega. **Nunca invente** prova, número, depoimento, resultado, nome de pessoa ou especialista, prazo ou oferta. A regra completa de sustentação está em `references/estrutura-body.md`.

## Promessa

A força da promessa é decisão do Thom, tomada na decisão **Promessa** de cada copy, antes do mini brief. Escreva a promessa que ele escolher, sem amaciar: nada de "pode", "ajuda a" ou "talvez" para diluir, e nenhum aviso do tipo "results may vary", a menos que ele peça. Promessa da marca sem documento não fica bloqueada: diga de onde ela vem ("tem prova", "só a marca diz", "sem fonte") e siga.

O cuidado que fica sempre é **não inventar prova** (a regra acima). Promessa forte pode; número, estudo, depoimento ou nome que não existem, não.

## Conferência de reprovação (só quando o Thom pedir)

Não fale de risco de reprovação na plataforma em nenhuma etapa: nem nas escolhas, nem no brief geral, no mini brief, na entrega ou nas revisões. Também não mude, enfraqueça nem evite nada na copy por causa disso. Avisos assim que vierem da pesquisa ou de um brief antigo ficam lá.

Quando ele pedir ("confere a reprovação da Copy 5"), confira só aquela copy por `references/reprovacao.md` e responda no chat. O texto não muda sem ele mandar.

## Idioma

A copy sai no idioma do anúncio: o que o Thom pedir; senão, o definido na pesquisa; na dúvida, pergunte. Mapa da copy, pendências e decisões saem em português.

Na versão no idioma do anúncio, **tudo** fica nesse idioma: títulos das seções, rótulos das peças, a linha do topo, a contagem de palavras e as instruções para quem grava ou edita. Nada de português nela (o modelo em inglês está em **Entrega**). A versão em português é a tradução, com os títulos em português.

O brief geral sai no idioma do anúncio (vale como o pedido de outro idioma que `brief.md` da pesquisa prevê). Quando o anúncio não for em português, brief geral e copy ganham também uma tradução em português, para ele ler (veja **Entrega**). O mini brief sai em português, no chat.

## Processo (ordem fixa)

Nenhum passo pode ser pulado. Ler a referência não é aplicar: cada passo de 1 a 6 deixa o resultado escrito no arquivo de checagens (seção **Checagens**), na hora em que é feito, não no fim. Sem as checagens completas, o gerador não cria o Word da copy.

0. **Mapa da copy** — antes de escrever, preencha em poucas linhas:
   - Big idea (a frase aprovada no mini brief), big promise, provas disponíveis, destino/oferta (os 4 pilares de `references/revisao-de-copy.md`)
   - Avatar, nível de consciência, sofisticação, formato criativo, dor ou desejo principal, crença principal, mecanismo, variável do teste
1. **Hook**, fala e gancho visual → `references/formula-hook.md` e `references/briefing-de-edicao.md`. A disputa acontece antes do mini brief; aqui entra o hook que o Thom escolheu, sem mudar nada nele. Se ele não passar em alguma checagem (tamanho, por exemplo), mostre qual e pergunte
2. **Body**, começando pela frase de aterrissagem → `references/estrutura-body.md`
3. **CTA**, o fechamento inteiro → `references/formula-cta.md`
4. **Revisão** → `references/revisao-de-copy.md`, na ordem de lá, com as notas de leitura abaixo
5. **Briefing de edição**, com a fala já revisada → `references/briefing-de-edicao.md`
6. **Checagem de coerência**:
   - O body cumpre a promessa do hook?
   - O looping aberto no hook fecha no body, ou o destino confirma que entrega a resposta?
   - Algum número, estudo, depoimento, nome, prazo ou urgência foi inventado? Alguma hipótese da pesquisa virou dado?
   - O CTA usa o mesmo motor (dor, benefício, curiosidade) do hook e do body?
   - As peças entregues (vídeo, legenda, título, botão) apontam para o mesmo destino?
   - O briefing de edição combina com a fala final?
   - A contagem de palavras cabe no tempo de locução?

## Checagens

Arquivo interno, para a trava do gerador: `~/pesquisas/<produto>/docx_fonte/Checagens N - <ideia>.txt`, em português, sempre sobre a versão no idioma do anúncio. Não vira Word nem vai para a pasta do produto: o Thom analisa só o brief e a copy. Os títulos e rótulos são estes, nesta ordem (o gerador confere pelo nome):

```
# Checagens: Copy N - <ideia>

## Hook H1
"<o hook>"
- Chamar atenção: sim. "<trecho>" <por quê>
- Segmentar: ...
- Promessa: ...
- Dor ou benefício: ...
- Curiosidade: ...
- Força: sim. <o sentimento, o que está em jogo e por que prende em vez de resumir>
- Gancho visual: sim. <o que aparece e por que faz parar, mesmo sem som>
Resultado: N de 5      (conta só os cinco primeiros)

## Disputa do hook
- "<candidato>": <venceu, ou por que caiu>     (pelo menos 10; se o hook já estava decidido, só a linha "hook já decidido: <por quem e quando>")

## Hook alternativo 1     (um por hook alternativo, todos)

## Corpo, parágrafo 1     (um por parágrafo do corpo, todos)
"<começo do parágrafo>"
- Confuso: não. <por quê>
- Incrível demais: ...
- Chato: ...
- Novo: <em uma linha, o que só este parágrafo traz>
- Fala se sustenta sozinha: sim. <por quê> | não. <o visual que entra>
- Ajuste: <o que mudou ou foi cortado> | nenhum, porque <motivo>

## Corpo inteiro
- Aterrissagem: sim. "<a primeira frase do corpo>" <como mostra do que se trata e prende de novo>
- Continuidade / Escolha / Identificação / Sustentação / Benefício / Especificidade / Direção

## CTA
- Ação clara / Destino / Sem súplica / Reativar o problema / Contraste / Curiosidade / Fala se sustenta sozinha

## Quatro pilares
- Big Idea / Big Promise / Prova / Oferta

## Auto-revisão
- Clareza / Energia / Especificidade / Redundância / Credibilidade
- Perguntas: não. <nenhuma pergunta no texto> | sim. "<cada uma>" <por que em afirmação ficaria mais fraca>
- Fala natural: sim. <o que a leitura em voz alta mudou, ou por que nada mudou>

## Coerência
- Promessa do hook / Looping / Prova inventada / Motor do CTA / Peças e destino / Briefing e fala / Tempo de locução

## O que a revisão mudou
- antes: "<trecho>" → depois: "<trecho>"   (ou por que nada mudou)

## Mapa da copy      (interno, não conferido pelo gerador)
## Decisões          (interno, não conferido pelo gerador)
```

Nas seções com `/`, cada nome vira uma linha `- Nome: ...`. Regras de cada linha:
- começa com sim, não ou parcial, seguido do porquê (menos "Novo" e "Ajuste", que são texto livre);
- nos cinco elementos do hook e em Confuso, Incrível demais e Chato, todo "sim" cita o trecho da copy entre aspas;
- nada de "ok", "atende" ou "cumpre" sozinho;
- hook com menos de 3 elementos é reescrito antes de seguir, porque todo hook que escalou tem 3 ou mais (`formula-hook.md`);
- "Chamar atenção" e "Curiosidade" têm de ser "sim" em todo hook, e todo hook cabe em 2 linhas (até 2 frases e 20 palavras). Se não couber, reescreva: o gerador recusa;
- "Força", "Gancho visual", "Aterrissagem", "Ação clara", "Destino", "Sem súplica", "Big Idea" e "Fala natural" também têm de ser "sim";
- dois parágrafos com o mesmo "Novo" são repetição: junte ou corte um;
- vídeo com mais de 150 palavras faladas precisa de "sim" em Reativar o problema, Contraste e Curiosidade; nos outros anúncios, em pelo menos uma das três;
- parágrafo ou CTA com "não" em "Fala se sustenta sozinha" pede a linha "Visuais" no briefing de edição;
- anúncio de texto não tem as linhas "Gancho visual", "Fala se sustenta sozinha" e "Briefing e fala";
- as checagens valem para o texto final: parágrafo cortado não ganha seção, entra em "O que a revisão mudou";
- quando a checagem achar problema, corrija a copy e registre em "O que a revisão mudou".

Confira sozinho a qualquer momento: `python scripts/conferir.py copy "<copy>.txt" "<checagens>.txt"`.

## Notas de leitura da revisão

Ao aplicar `revisao-de-copy.md`:

- **Palavras muleta:** fala literal do público vinda da planilha não se corta por dentro.
- **Superlativos e promessa:** o corte e o CUB não diminuem a promessa que o Thom escolheu. Se faltar sustentação, aproxime uma prova que exista ou deixe como está.
- **Qualificadores:** não acrescente "pode", "ajuda a" ou "talvez" para amaciar promessa. Use só se o Thom quiser ou se o tom da fala pedir.
- **Pergunta extra:** essa frase caberia, sem mudar nada, em anúncio de outro produto ou nicho? Se sim, procure uma versão mais específica.

## Prioridade em caso de conflito

1. Não inventar prova, e as restrições que o próprio Thom der
2. Escolhas do autor (mini brief e revisões dele) e fatos do brief geral e da planilha
3. Regras da etapa (hook, body, CTA)
4. A revisão é o filtro final de tudo

A escolha do autor decide o argumento e a força da promessa. Sugestões da pesquisa (interpretações, hipóteses, rotas) orientam, mas não passam por cima dos itens 1 e 2.

## Entrega

Brief geral e copy vão em arquivos Word, na pasta do produto dentro da pasta aberta (`<produto>/`, seção 7 de `references/ponte-spy.md`):

| Idioma do anúncio | Arquivos |
|---|---|
| Português | `Brief - <produto>.docx` (um por produto) e `Copy N - <ideia>.docx` |
| Outro, ex.: inglês | `Brief - <produto> (EN).docx` e `Brief - <produto> (PT).docx`; `Copy N - <ideia> (EN).docx` e `Copy N - <ideia em português> (PT).docx` |

**Como gerar:** escreva o texto em `~/pesquisas/<produto>/docx_fonte/<nome>.txt` e rode, a partir da pasta desta skill, `python scripts/gerar_docx.py "<fonte>.txt" "<pasta aberta>/<produto>/<nome>.docx"`. O formato da fonte está no topo do script: `#` título, `##` seção, `-` item, linha em branco entre parágrafos. Não use outro jeito de gerar Word.

**Travas do gerador:**
- **Brief geral:** confere se estão todas as perguntas do brief geral. Faltando algo, não gera: complete e rode de novo.
- **Copy:** só sai com `--checagens "<checagens>.txt"` no fim do comando, nas duas versões, com o mesmo arquivo de checagens. Ele confere um hook checado para cada hook da copy, um parágrafo checado para cada parágrafo do corpo, a frase de aterrissagem, o fechamento, o briefing de edição e todas as seções da **Checagens**. Faltando passo, não gera: volte ao passo que faltou, faça, e rode de novo. Nunca contorne a trava (outro nome de arquivo, outro jeito de gerar Word).

**O documento tem de parecer escrito por uma pessoa:**
- parágrafos normais, títulos curtos, poucos tópicos (só onde ajudam a ler);
- negrito só nos títulos, e o script já faz isso. Nada de `**`, emoji, tabela ou cor: o script recusa;
- a versão em português é tradução fiel, para leitura. Não reescreve, não melhora e não muda número. Falas do público e textos de anúncio citados ficam no original, com a tradução entre parênteses. A primeira linha avisa: "Tradução para leitura. O anúncio vai ao ar em [idioma]." Contagem de palavras e tempo de locução valem pela versão no idioma do anúncio.

Todo ajuste pedido depois vale para as duas versões: refaça as duas fontes, gere de novo e diga quais arquivos mudaram. No chat, entregue só um resumo curto: o H1, as pendências (veja abaixo), uma linha das checagens (ex.: "H1 com 5 de 5; 11 parágrafos revisados; 4 ajustes da revisão") e os caminhos; o texto da copy fica nos arquivos. O briefing de edição entra em todo vídeo; das peças, inclua só as que o mini brief ou o Thom pedem. Termine a mensagem com a pergunta da **Revisão do Thom**.

Copy de vídeo, na fonte:

```
# Copy N: [ideia]

[uma linha: formato, duração, idioma]

## H1

[hook: até 2 linhas, até 20 palavras]

## Corpo

[frase de aterrissagem]

[frase ou bloco]

## CTA

[fechamento]

## Briefing de edição

Gancho visual: [o que aparece nos primeiros segundos]

Visuais: [trecho da fala e o que aparece nele, onde precisar]

Texto na tela: [o que e em que momento]

Ritmo: [se aplicável]

Som: [se aplicável]

Referência visual: [se houver]

## Peças

Legenda: [se pedida]

Título: [se aplicável]

Botão: [se aplicável]

Palavras faladas: [n]. Locução estimada: [s] s.
```

Na versão em inglês, os mesmos blocos com títulos e rótulos em inglês:

```
# Copy N: [idea]

[one line: format, length, language]

## Hook

[hook]

## Body

[landing line]

[line or block]

## CTA

[closing]

## Editing brief

Visual hook: [what appears in the first seconds]

Visuals: [line and what appears on it, where needed]

On-screen text: [what and when]

Pacing: [if applicable]

Sound: [if applicable]

Visual reference: [if any]

## Ad assets

Caption: [if requested]

Headline: [if applicable]

Button: [if applicable]

Spoken words: [n]. Estimated voiceover: [s] s.
```

Hooks alternativos, quando pedidos, ficam em `## Alternative hooks`, no mesmo formato `- H2: "<hook>"`. O gerador confere: versão com `(EN)` (ou outro idioma que não PT) no nome do arquivo e título ou rótulo em português não sai.

Em espanhol, os títulos são `## Gancho`, `## Cuerpo`, `## CTA`, `## Briefing de edición` (com `Gancho visual:` e `Visuales:`) e `## Ganchos alternativos`. Para outro idioma, acrescente antes os nomes dos títulos em `scripts/conferir.py`.

Copy de texto: hook, corpo, CTA, título e botão quando aplicáveis, com os mesmos títulos e sem briefing de edição. A linha do topo começa com "Anúncio de texto" ("Text ad" em inglês): é por ela que o gerador sabe que não é vídeo.

**A copy é entregue como do Thom.** Nada no Word mostra bastidor: não cite autor, Thom, skill, Claude, pesquisa, planilha, brief, mini brief nem checagens, e não justifique escolhas ("decisão do autor", "por decisão", "sem X porque..."). O que ficou de fora da copy não se menciona (nada de "sem aviso fixo"). Instrução de produção vai no briefing de edição, direta e sem explicar o motivo. O gerador recusa os termos de bastidor.

**O Word da copy tem só a copy**, com o briefing de edição e as peças: é o que o Thom entrega. O gerador recusa seção de mapa, pendências, decisões ou riscos no arquivo. O resto fica assim:

- **Mapa da copy** (o resumo do passo 0) e **Decisões** (o que a skill assumiu: nível de consciência inferido, nome chiclete sugerido, exceções de oralidade usadas, aba mapeada pelo sentido; e de onde veio cada decisão do autor): são internos. Escreva no arquivo de checagens, em `## Mapa da copy` e `## Decisões`. Não vão para o Thom.
- **Pendências**: vão no chat, na entrega, em português e em poucas linhas: cada `[FALTA]` e `[PROVA]` que ficou no texto. Sem nenhum, diga só que não há pendência.
- **Hooks alternativos**: só quando o Thom pedir. Aí vão no mesmo Word, depois da copy, com o título `## Hooks alternativos`, um por linha no formato `- H2: "<hook>"`; o gancho visual de cada um entra no briefing de edição quando for diferente do H1. Sem aspas duplas dentro do hook, cada um com até 2 linhas e 20 palavras, como o H1. Se ele não disser quantos, faça 4 ou 5, tirados da disputa, com abordagens de fato diferentes. Cada um cabe na duração, respeita as restrições do Thom e não inventa prova. Quando o mini brief diz que o teste é só do gancho, ficam iguais a big idea, o argumento, o body, a oferta e o CTA; hook que pede outra frase de aterrissagem vai com ela logo abaixo, em uma linha própria ("Aterrissagem: ..."; em inglês, "Landing line: ...").

## Revisão do Thom

Depois de entregar a copy, pergunte: "O que você gostou e o que não gostou?" e espere.

- Ele responde do jeito dele. Mude só o que ele apontou; o resto fica como está.
- Passe as checagens de novo nas partes mexidas (hook, parágrafos, CTA, briefing de edição, coerência), atualize o arquivo de checagens e gere de novo as duas versões do Word com a trava.
- No chat, em 2 ou 3 linhas, diga o que mudou, as pendências novas, se houver, e pergunte de novo.
- Repita até ele dizer "aprovado".
- Copy aprovada não se refaz porque uma regra desta skill mudou. Se ele pedir ajuste numa copy antiga e o gerador cobrar algo que não existia (disputa do hook, gancho visual, frase de aterrissagem, fechamento, briefing de edição), diga o que falta e pergunte antes de mexer além do que ele apontou.

Em cada rodada, registre em `## Revisão do Thom` do arquivo da copy (`~/pesquisas/<produto>/copies/Copy N - <ideia>.md`) o que ele gostou e o que não gostou, com as palavras dele. Nas próximas copies do mesmo produto, leia essas revisões antes de escrever e evite de saída o que ele já reprovou.

Quando ele aprovar ou recusar um hook, no mini brief ou na copy, registre também na régua (`~/pesquisas/hooks-do-thom.md`): o hook, a copy, as palavras dele e o motivo. Aprovar a copy inteira não quer dizer que o hook é forte: só entra em `## Fortes` o hook que ele elogiou.

## Resultado do anúncio

Só quando o Thom contar como um anúncio foi. Não cobre: copy sem resultado aparece no resumo como "sem resultado ainda". Registre em `## Resultado` do arquivo da copy, com os números que ele der e nenhum inventado:

- **Situação:** *validado* (há resultado suficiente de que funciona), *não validado* (rodou o suficiente e foi mal) ou *inconclusivo* (gastou pouco, ou mudaram coisas demais para saber o motivo). Na dúvida, inconclusivo. Se rodou o suficiente ou não, quem diz é o Thom.
- **O que aprendemos:** o motivo provável, escrito como hipótese, e o que ainda não se sabe.
- **Próximo passo:** o que vale repetir, mudar ou testar.

O que falhou foi aquela combinação de hook, ideia, avatar e formato, não o formato inteiro: um depoimento que foi mal não prova que depoimento não funciona. Uma métrica sozinha também não prova o motivo.

## Manutenção

A pesquisa só recebe novidades quando o Thom pedir (seção **Atualização da pesquisa**). Para só ver o que mudou no original, sem trazer: `python scripts/auditar_spy.py --remoto`. Detalhes na seção 6 de `references/ponte-spy.md`. No Windows, o que foi adaptado está em `windows/LEIA-ME.md`. O gerador de Word precisa do pacote `python-docx` e usa `scripts/conferir.py` nas travas.
