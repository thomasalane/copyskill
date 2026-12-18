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

## Tamanho do brief

O brief tem de caber em 1 a 2 páginas. As perguntas e a ordem continuam as de `brief.md` da pesquisa; o que muda é o tamanho de cada resposta. O que for cortado vai para um anexo no fim do mesmo Word, e nada se perde.

| Pergunta | No brief |
|---|---|
| Público | 3 a 4 linhas, as 2 falas mais fortes com link, contraprova e limites em 1 linha |
| Consciência | 2 a 3 linhas, sofisticação incluída |
| Ideia central | 3 a 4 linhas |
| Evidência | os 3 fatos mais fortes (com link), 1 interpretação, 1 hipótese e 1 linha "o que pode provar que está errada" |
| Objeção | 1 objeção e 1 fala com link |
| Promessas | a principal em 3 linhas (a promessa, de onde vem, risco de reprovação) e no máximo 3 outras, uma linha cada |
| Avatar | a escolha, o porquê e o plano principal; planos alternativos em 1 linha |
| Formato | 2 a 3 linhas |
| Referência visual | até 4, uma linha cada: marca, link, dias no ar e o que copiar |
| Teste | 3 linhas: o que muda, a métrica e o que fazer se ganhar, empatar ou perder |
| Riscos de reprovação | só os altos, no máximo 3, cada um com a versão mais segura |
| Destino | 1 a 2 linhas |

Depois do brief, na fonte, uma linha `---` (o Word começa página nova) e a seção **Anexo da pesquisa** ("Research appendix" na versão em inglês), com o que ficou de fora, na ordem das perguntas: as outras falas, as outras promessas com origem e risco, os riscos médios, os planos alternativos, as condições de quem aparece e os limites da amostra. Sem anexo quando não sobrar nada.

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

**O documento tem de parecer escrito por uma pessoa:**
- parágrafos normais, títulos curtos, poucos tópicos (só onde ajudam a ler);
- negrito só nos títulos, e o script já faz isso. Nada de `**`, emoji, tabela ou cor: o script recusa;
- a versão em português é tradução fiel, para leitura. Não reescreve, não melhora e não muda número. Falas do público e textos de anúncio citados ficam no original, com a tradução entre parênteses. A primeira linha avisa: "Tradução para leitura. O anúncio vai ao ar em [idioma]." Contagem de palavras e tempo de locução valem pela versão no idioma do anúncio.

Todo ajuste pedido depois vale para as duas versões: refaça as duas fontes, gere de novo e diga quais arquivos mudaram. No chat, entregue só um resumo curto (o H1 e quantas pendências) e os caminhos; o texto inteiro fica nos arquivos. Inclua só as peças que o brief pede.

Copy de vídeo, na fonte:

```
# Copy N: [ideia]

[uma linha: formato, duração, idioma]

## H1

[hook]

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

Depois da copy, no mesmo arquivo, uma seção para cada item:

- **Hooks alternativos**: 4 ou 5, para fechar 5–6 ganchos sobre o mesmo body (o padrão da etapa 3; se o Thom pedir outra quantidade, vale o pedido). Abordagens de fato diferentes, não troca de sinônimo: 5 distintos bastam, não force o sexto. Cada um cabe na duração, respeita as restrições do Thom e não inventa prova; marque o risco de reprovação ao lado de cada um.
  - Se a variável do teste no brief é o gancho: conceito, argumento, body, oferta e CTA ficam iguais. Hook que pede outra ponte vai marcado como "teste de abertura completa", com a ponte junto.
  - Se a variável é outra: entregue os hooks como banco de alternativas, separados, e lembre que o gancho fica constante no teste.
- **Mapa da copy**: o resumo do passo 0
- **Pendências**: todos os `[FALTA]` e `[PROVA]`, e a seção "Riscos de reprovação" (`references/reprovacao.md`)
- **Decisões**: o que a skill assumiu (nível de consciência inferido, nome chiclete sugerido, exceções de oralidade usadas, aba mapeada pelo sentido) e de onde veio cada decisão do autor (pedido, brief ou planilha)

## Manutenção

A pesquisa muda com frequência; a atualização roda sozinha no começo de toda execução. Para rodar só a auditoria, sem atualizar: `python scripts/auditar_spy.py`. Detalhes na seção 6 de `references/ponte-spy.md`. No Windows, o que foi adaptado está em `windows/LEIA-ME.md`. O gerador de Word precisa do pacote `python-docx`.
