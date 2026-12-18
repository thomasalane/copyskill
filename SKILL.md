---
name: copyskill
description: Do produto ao anúncio num fluxo só. Pesquisa o produto (Biblioteca de Anúncios da Meta, concorrentes, voz do cliente no TikTok, Reddit e YouTube), monta o brief e escreve a copy de resposta direta (hook, body, CTA e revisão) para anúncios em vídeo ou texto. Use quando o usuário trouxer um produto para pesquisar ou anunciar, pedir "pesquisa esse produto", "espiona o nicho de X", um brief, ou pedir copy, anúncio, hook ou CTA, com ou sem pesquisa pronta.
---

# Pesquisa e Escrita de Copy

Esta skill vai do produto ao anúncio em três etapas, na mesma conversa e a partir de qualquer pasta:

| Etapa | O que sai | Roteiro |
|---|---|---|
| 1. Pesquisa | Planilha | `pesquisa/.claude/skills/pesquisa-produto-automatica/SKILL.md` |
| 2. Brief | Brief em inglês | `pesquisa/.claude/skills/pesquisa-produto-automatica/references/brief.md` |
| 3. Escrita | Anúncio | Este arquivo, a partir de **Entradas** |

As etapas 1 e 2 são da skill de pesquisa de Oseias623 (`arquiteto-de-pesquisa`, licença MIT), incluída inteira em `pesquisa/`. Não edite nada lá dentro: as atualizações vêm do repositório original. Antes da etapa 1 ou 2, leia a seção 7 de `references/ponte-spy.md`, que diz como rodar aquele roteiro fora da pasta dele.

Fora do escopo: VSL completa. Advertorial só pela etapa 2b da pesquisa, quando o Thom pedir.

## Antes de tudo: atualizar a pesquisa

Em toda execução, antes de qualquer etapa, rode `python scripts/atualizar_pesquisa.py` desta pasta (`python3` fora do Windows). Ele busca a versão atual do repositório original, junta em `pesquisa/` o que for novo e roda a auditoria da ponte. Pela saída:

- **0**: siga. Se a auditoria disser que a versão auditada pode subir, troque a linha **Versão auditada** de `references/ponte-spy.md` pelo hash indicado e faça commit.
- **1**: a pesquisa mudou em arquivos que a ponte usa. Leia as mudanças, ajuste a ponte conforme a seção 6 de `references/ponte-spy.md`, troque a versão auditada e faça commit. Se o ajuste não couber agora, avise o Thom em uma linha e siga.
- **2**: não deu para checar ou atualizar (sem rede, alteração pendente, conflito). Avise o Thom em uma linha, siga com a versão local e registre em **Decisões**.

Se houve commit novo, faça `git push` no repositório desta skill, para o GitHub ficar igual.

## Por onde começar

| O Thom trouxe | Comece por |
|---|---|
| Um produto, sem pesquisa | Etapa 1 |
| Planilha pronta, sem brief aprovado | Decisões do autor, depois etapa 2 |
| Brief aprovado por ele e planilha | Etapa 3 |
| Pedido de uma etapa só | Só ela |
| Pedido de copy, e ele não quer pesquisar agora | Etapa 3, com `[FALTA: ...]` e `[PROVA: ...]` onde faltar |

Antes de concluir que não há pesquisa, procure em `~/pesquisas/` e na pasta aberta. Arquivos dentro de uma pasta `anterior/` são versões descartadas: não valem como brief, copy nem decisão.

## Decisões do autor (entre a pesquisa e o brief)

Com a planilha pronta e sem brief aprovado, ajude o Thom a decidir. Mostre as 3 rotas da aba `0 - Comece aqui`, uma linha cada, em linguagem simples, e faça as perguntas nesta ordem:

1. **Rota:** de qual rota parte (pode misturar rotas ou trazer uma ideia própria)
2. **Conceito:** a ideia central, nas palavras dele
3. **Promessa:** a promessa principal e a força dela
4. **Formato:** tipo de anúncio e duração
5. **Produção:** como é gravado e quem aparece ou fala

Na **Promessa**, mostre a promessa principal que sai do conceito em três forças (forte, média e segura). Para cada uma: de onde vem (tem prova, só a marca diz, sem fonte), o risco de reprovação (`references/reprovacao.md`) e a sua opinião. Ele escolhe uma ou reescreve com as palavras dele. A escolhida é a promessa principal do brief e da copy.

Uma pergunta por mensagem, no chat (nada de formulário), com as opções que a pesquisa sustenta explicadas em linguagem simples. Pule a que ele já respondeu.

A cada resposta, antes da próxima pergunta, opine e faça um brainstorm curto sobre aquela escolha:

- o que a pesquisa sustenta nela (com número ou link da planilha);
- o que pode dar errado ou derrubar a ideia;
- o risco de essa escolha ser reprovada na plataforma (`references/reprovacao.md`) e o que depende de prova real;
- se combina com as decisões já tomadas;
- 2 ou 3 variações ou ajustes concretos.

Termine perguntando se ele fecha assim ou quer ajustar. Quando ele confirmar, faça a próxima pergunta na mesma mensagem. Você pode recomendar, dito como sugestão; a decisão é dele, e escolher uma rota não aprova o formato nem a produção sugeridos nela. Se ele mandar várias escolhas juntas, opine sobre uma de cada vez, nesta ordem.

Com as cinco confirmadas, faça o brief.

## Brief enxuto

Mesmas perguntas, mesma ordem e mesmo jeito de escrever de `brief.md` da pesquisa, só mais enxuto: mire uns dois terços do tamanho que sairia sem esta regra. Não há limite de linhas por pergunta.

- Frases completas, que quem não viu a pesquisa entende. Encurte escolhendo o que entra, nunca tirando palavras de dentro da frase.
- Não repita a mesma informação em duas perguntas.
- Deixe de fora só o que não muda nenhuma decisão de quem escreve, grava ou aprova o anúncio. Na dúvida, fica.
- Sempre ficam: a promessa principal e as outras promessas, cada uma com a origem e o risco de reprovação; os riscos de reprovação com a versão mais segura; o 18+, quando for saúde sexual; anúncio da marca já removido pela plataforma, quando houver; as falas principais do público, com link; o que pode provar que a ideia está errada.
- Sem anexo: o detalhe continua na planilha.
- Antes de entregar, confira se cada frase encurtada diz o mesmo que a pesquisa.

## Parada depois do brief

Entregue o brief em Word (veja **Entrega**) e pare. No chat, até 6 linhas em português: a ideia, o que ficou "To be defined", as promessas e de onde vem cada uma, os riscos de reprovação e os caminhos dos arquivos. Não suba nada no Drive, a menos que ele peça.

A copy só começa quando ele aprovar o brief de forma explícita ("aprovado", "pode escrever"). Se ele pedir ajuste, refaça o brief nas duas versões e pare de novo.

## Entradas

- **Brief** (etapa 2, no idioma do anúncio, Psychology → Production → CTA): público, consciência, ideia central, evidências, objeção, claims sustentados, avatar, formato, referência visual, teste e destino.
- **Planilha de pesquisa** (etapa 1): produto, voz do cliente, públicos e consciência, termos do nicho, banco de ganchos, transcrições, oferta e destino.

Como cada campo do brief e cada aba da planilha entram na escrita, e o que é decisão, fato ou sugestão: `references/ponte-spy.md`. Leia antes do passo 0.

**Pré-condição:** brief aprovado pelo Thom, quando a copy vem de um brief. Conceito, formato e produção precisam ser escolha do autor, registrada no pedido atual, no brief ou na planilha. Se algum estiver pendente, ou se o anúncio tiver alguém falando e não estiver definido quem, pergunte ao Thom só o que falta. Onde procurar e o que conta como pendente: seção 1 de `references/ponte-spy.md`.

Se faltar outra coisa, escreva mesmo assim, marque no texto `[FALTA: ...]` ou `[PROVA: ...]` e liste na entrega. **Nunca invente** prova, número, depoimento, resultado, nome de pessoa ou especialista, prazo ou oferta. A regra completa de sustentação está em `references/estrutura-body.md`.

## Promessa e risco de reprovação

A força da promessa é decisão do Thom, tomada na decisão **Promessa**, antes do brief. Escreva a promessa que ele escolher, sem amaciar: nada de "pode", "ajuda a" ou "talvez" para diluir, e nenhum aviso do tipo "results may vary", a menos que ele peça. Promessa da marca sem documento não fica bloqueada: diga de onde ela vem ("tem prova", "só a marca diz", "sem fonte") e siga.

Dois cuidados ficam sempre:

- **Não inventar prova** (a regra acima). Promessa forte pode; número, estudo, depoimento ou nome que não existem, não.
- **Risco de reprovação na plataforma:** confira tudo por `references/reprovacao.md`, em cada decisão, no brief e na copy. O texto escolhido não muda; o risco e uma versão mais segura vão em Pendências.

## Idioma

A copy sai no idioma do anúncio: o que o Thom pedir; senão, o definido na pesquisa; na dúvida, pergunte. Mapa da copy, pendências e decisões saem em português.

O brief sai no idioma do anúncio (vale como o pedido de outro idioma que `brief.md` da pesquisa prevê). Quando o anúncio não for em português, brief e copy ganham também uma tradução em português, para ele ler (veja **Entrega**).

## Processo (ordem fixa)

Nenhum passo pode ser pulado. Ler a referência não é aplicar: cada passo de 1 a 6 deixa o resultado escrito no arquivo de checagens (seção **Checagens**), na hora em que é feito, não no fim. Sem as checagens completas, o gerador não cria o Word da copy.

0. **Mapa da copy** — antes de escrever, preencha em poucas linhas:
   - Big Idea, Big Promise, provas disponíveis, destino/oferta (os 4 pilares de `references/revisao-de-copy.md`)
   - Avatar, nível de consciência, sofisticação, formato criativo, dor ou desejo principal, mecanismo, variável do teste
1. **Hook** → `references/formula-hook.md`
2. **Body** → `references/estrutura-body.md`
3. **CTA** → `references/formula-cta.md`
4. **Revisão** → `references/revisao-de-copy.md`, com as notas de leitura abaixo
5. **Checagem de reprovação** → `references/reprovacao.md`
6. **Checagem de coerência**:
   - O body cumpre a promessa do hook?
   - O looping aberto no hook fecha no body, ou o destino confirma que entrega a resposta?
   - Algum número, estudo, depoimento ou nome foi inventado? Alguma hipótese da pesquisa virou dado?
   - O CTA usa o mesmo motor (dor, benefício, curiosidade) do hook e do body?
   - As peças entregues (vídeo, legenda, título, botão) apontam para o mesmo destino?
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
Resultado: N de 5

## Hook alternativo 1     (um por hook alternativo, todos)

## Corpo, parágrafo 1     (um por parágrafo do corpo, todos)
"<começo do parágrafo>"
- Confuso: não. <por quê>
- Incrível demais: ...
- Chato: ...
- Ajuste: <o que mudou> | nenhum, porque <motivo>

## Corpo inteiro
- Continuidade / Escolha / Identificação / Sustentação / Benefício / Especificidade / Direção

## CTA
- Ação clara / Destino / Reforço / Motivo para agora / Redução de risco

## Quatro pilares
- Big Idea / Big Promise / Prova / Oferta

## Auto-revisão
- Clareza / Energia / Especificidade / Redundância / Credibilidade

## Reprovação
- <cada risco de reprovação.md, ou "Nenhum risco alto ou médio encontrado">

## Coerência
- Promessa do hook / Looping / Prova inventada / Motor do CTA / Peças e destino / Tempo de locução

## O que a revisão mudou
- antes: "<trecho>" → depois: "<trecho>"   (ou por que nada mudou)

## Mapa da copy      (interno, não conferido pelo gerador)
## Decisões          (interno, não conferido pelo gerador)
```

Nas seções com `/`, cada nome vira uma linha `- Nome: ...`. Regras de cada linha:
- começa com sim, não ou parcial, seguido do porquê;
- no hook e nos parágrafos, todo "sim" cita o trecho da copy entre aspas;
- nada de "ok", "atende" ou "cumpre" sozinho;
- hook com menos de 3 elementos é reescrito antes de seguir, porque todo hook que escalou tem 3 ou mais (`formula-hook.md`);
- "Chamar atenção" e "Curiosidade" têm de ser "sim" em todo hook, e todo hook cabe em 2 linhas (até 2 frases e 20 palavras). Se não couber, reescreva: o gerador recusa;
- quando a checagem achar problema, corrija a copy e registre em "O que a revisão mudou".

Confira sozinho a qualquer momento: `python scripts/conferir.py copy "<copy>.txt" "<checagens>.txt"`.

## Notas de leitura da revisão

Ao aplicar `revisao-de-copy.md`:

- **Palavras muleta:** corte sempre que forem dispensáveis. Exceções: fala literal do público vinda da planilha e roteiro falado (UGC, personagem) quando a palavra caracteriza a voz. Nunca acrescente vícios de linguagem para simular espontaneidade.
- **Qualificadores:** não acrescente "pode", "ajuda a" ou "talvez" para amaciar promessa. Use só se o Thom quiser ou se o tom da fala pedir.
- **Pergunta extra:** essa frase caberia, sem mudar nada, em anúncio de outro produto ou nicho? Se sim, procure uma versão mais específica.

## Prioridade em caso de conflito

1. Não inventar prova, e as restrições que o próprio Thom der
2. Escolhas do autor e fatos do brief e da planilha
3. Regras da etapa (hook, body, CTA)
4. A revisão é o filtro final de tudo

A escolha do autor decide o argumento e a força da promessa. Sugestões da pesquisa (interpretações, hipóteses, rotas) orientam, mas não passam por cima dos itens 1 e 2. O risco de reprovação se aponta sempre e nunca troca o texto sozinho.

## Entrega

Brief e copy vão em arquivos Word, na pasta do produto dentro da pasta aberta (`<produto>/`, seção 7 de `references/ponte-spy.md`):

| Idioma do anúncio | Arquivos |
|---|---|
| Português | `Brief N - <ideia>.docx` e `Copy N - <ideia>.docx` |
| Outro, ex.: inglês | `Brief N - <ideia> (EN).docx` e `Brief N - <ideia em português> (PT).docx`; o mesmo para a copy |

**Como gerar:** escreva o texto em `~/pesquisas/<produto>/docx_fonte/<nome>.txt` e rode, a partir da pasta desta skill, `python scripts/gerar_docx.py "<fonte>.txt" "<pasta aberta>/<produto>/<nome>.docx"`. O formato da fonte está no topo do script: `#` título, `##` seção, `-` item, linha em branco entre parágrafos. Não use outro jeito de gerar Word.

**Travas do gerador:**
- **Brief:** confere se estão todas as perguntas do modelo, a seção de riscos de reprovação e, em saúde sexual, o "18+". Faltando algo, não gera: complete e rode de novo.
- **Copy:** só sai com `--checagens "<checagens>.txt"` no fim do comando, nas duas versões, com o mesmo arquivo de checagens. Ele confere um hook checado para cada hook da copy, um parágrafo checado para cada parágrafo do corpo e todas as seções da **Checagens**. Faltando passo, não gera: volte ao passo que faltou, faça, e rode de novo. Nunca contorne a trava (outro nome de arquivo, outro jeito de gerar Word).

**O documento tem de parecer escrito por uma pessoa:**
- parágrafos normais, títulos curtos, poucos tópicos (só onde ajudam a ler);
- negrito só nos títulos, e o script já faz isso. Nada de `**`, emoji, tabela ou cor: o script recusa;
- a versão em português é tradução fiel, para leitura. Não reescreve, não melhora e não muda número. Falas do público e textos de anúncio citados ficam no original, com a tradução entre parênteses. A primeira linha avisa: "Tradução para leitura. O anúncio vai ao ar em [idioma]." Contagem de palavras e tempo de locução valem pela versão no idioma do anúncio.

Todo ajuste pedido depois vale para as duas versões: refaça as duas fontes, gere de novo e diga quais arquivos mudaram. No chat, entregue só um resumo curto: o H1, as pendências (veja abaixo), uma linha das checagens (ex.: "H1 com 5 de 5; 11 parágrafos revisados; 4 ajustes da revisão") e os caminhos; o texto da copy fica nos arquivos. Inclua só as peças que o brief pede.

Copy de vídeo, na fonte:

```
# Copy N: [ideia]

[uma linha: formato, duração, idioma]

## H1

[hook: até 2 linhas, até 20 palavras; a ponte vai para o corpo]

## Corpo

[frase ou bloco]

[frase ou bloco]

## CTA

[cta]

## Peças

Legenda: [se pedida]

Título: [se aplicável]

Botão: [se aplicável]

Palavras faladas: [n]. Locução estimada: [s] s.
```

Copy de texto: hook, corpo, CTA, título e botão quando aplicáveis, com os mesmos títulos.

**O Word da copy tem só a copy**, nada depois dela: é o que o Thom entrega. O gerador recusa seção de mapa, pendências, decisões ou riscos no arquivo. O resto fica assim:

- **Mapa da copy** (o resumo do passo 0) e **Decisões** (o que a skill assumiu: nível de consciência inferido, nome chiclete sugerido, exceções de oralidade usadas, aba mapeada pelo sentido; e de onde veio cada decisão do autor): são internos. Escreva no arquivo de checagens, em `## Mapa da copy` e `## Decisões`. Não vão para o Thom.
- **Pendências**: vão no chat, na entrega, em português e em poucas linhas: cada `[FALTA]` e `[PROVA]` que ficou no texto e os riscos de reprovação (`references/reprovacao.md`), cada um com a versão mais segura. É aqui que o aviso de reprovação aparece sempre.
- **Hooks alternativos**: só quando o Thom pedir. Aí vão no mesmo Word, depois da copy, com o título `## Hooks alternativos`, um por linha no formato `- H2: "<hook>"`, sem aspas duplas dentro do hook, cada um com até 2 linhas e 20 palavras, como o H1. Se ele não disser quantos, faça 4 ou 5, com abordagens de fato diferentes, não troca de sinônimo. Cada um cabe na duração, respeita as restrições do Thom e não inventa prova; o risco de reprovação de cada um vai no chat. Se a variável do teste no brief é o gancho, conceito, argumento, body, oferta e CTA ficam iguais; hook que pede outra ponte vai marcado como "teste de abertura completa", com a ponte junto.

## Manutenção

A pesquisa muda com frequência; a atualização roda sozinha no começo de toda execução. Para rodar só a auditoria, sem atualizar: `python scripts/auditar_spy.py`. Detalhes na seção 6 de `references/ponte-spy.md`. No Windows, o que foi adaptado está em `windows/LEIA-ME.md`. O gerador de Word precisa do pacote `python-docx` e usa `scripts/conferir.py` nas travas.
