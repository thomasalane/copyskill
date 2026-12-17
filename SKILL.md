---
name: escrita-copy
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
| Planilha pronta, sem brief | Etapa 2 |
| Brief e planilha | Etapa 3 |
| Pedido de uma etapa só | Só ela |
| Pedido de copy, e ele não quer pesquisar agora | Etapa 3, com `[FALTA: ...]` e `[PROVA: ...]` onde faltar |

Antes de concluir que não há pesquisa, procure em `~/pesquisas/` e na pasta aberta.

**Parada obrigatória entre a etapa 1 e a 2:** mostre as 3 rotas da pesquisa e pergunte conceito, formato e produção. Essa escolha é do autor; não escolha por ele. Com a resposta, faça o brief e siga para a escrita sem pedir nova confirmação, salvo se ele pediu só uma etapa.

## Entradas

- **Brief** (etapa 2, em inglês, Psychology → Production → CTA): público, consciência, ideia central, evidências, objeção, claims sustentados, avatar, formato, referência visual, teste e destino.
- **Planilha de pesquisa** (etapa 1): produto, voz do cliente, públicos e consciência, termos do nicho, banco de ganchos, transcrições, oferta e destino.

Como cada campo do brief e cada aba da planilha entram na escrita, e o que é decisão, fato ou sugestão: `references/ponte-spy.md`. Leia antes do passo 0.

**Pré-condição:** conceito, formato e produção precisam ser escolha do autor, registrada no pedido atual, no brief ou na planilha. Se algum estiver pendente, ou se o anúncio tiver alguém falando e não estiver definido quem, pergunte ao Thom só o que falta. Onde procurar e o que conta como pendente: seção 1 de `references/ponte-spy.md`.

Se faltar outra coisa, escreva mesmo assim, marque no texto `[FALTA: ...]` ou `[PROVA: ...]` e liste na entrega. **Nunca invente** prova, número, depoimento, resultado, nome de pessoa ou especialista, prazo ou oferta. A regra completa de sustentação está em `references/estrutura-body.md`.

## Idioma

A copy sai no idioma do anúncio: o que o Thom pedir; senão, o definido na pesquisa; na dúvida, pergunte. Mapa da copy, pendências e decisões saem em português.

## Processo (ordem fixa)

0. **Mapa da copy** — antes de escrever, preencha em poucas linhas:
   - Big Idea, Big Promise, provas disponíveis, destino/oferta (os 4 pilares de `references/revisao-de-copy.md`)
   - Avatar, nível de consciência, sofisticação, formato criativo, dor ou desejo principal, mecanismo, variável do teste
1. **Hook** → `references/formula-hook.md`
2. **Body** → `references/estrutura-body.md`
3. **CTA** → `references/formula-cta.md`
4. **Revisão** → `references/revisao-de-copy.md`, com as notas de leitura abaixo
5. **Checagem de coerência**:
   - O body cumpre a promessa do hook?
   - O looping aberto no hook fecha no body, ou o destino confirma que entrega a resposta?
   - Cada afirmação tem sustentação que combina com ela? Algum claim bloqueado, interpretação ou hipótese do brief virou fato?
   - O CTA usa o mesmo motor (dor, benefício, curiosidade) do hook e do body?
   - As peças entregues (vídeo, legenda, título, botão) apontam para o mesmo destino?
   - A contagem de palavras cabe no tempo de locução?

## Notas de leitura da revisão

Ao aplicar `revisao-de-copy.md`:

- **Palavras muleta:** corte sempre que forem dispensáveis. Exceções: fala literal do público vinda da planilha e roteiro falado (UGC, personagem) quando a palavra caracteriza a voz. Nunca acrescente vícios de linguagem para simular espontaneidade.
- **Qualificadores:** "pode", "ajuda a", "talvez" ficam quando são necessários para a afirmação ser verdadeira. A revisão não transforma possibilidade em certeza.
- **Pergunta extra:** essa frase caberia, sem mudar nada, em anúncio de outro produto ou nicho? Se sim, procure uma versão mais específica.

## Prioridade em caso de conflito

1. Restrições e claims: claim bloqueado ou pendente e restrição explícita não são liberados por nada
2. Escolhas do autor e fatos do brief e da planilha
3. Regras da etapa (hook, body, CTA)
4. A revisão é o filtro final de tudo

A escolha do autor decide o argumento, mas não libera claim. Sugestões da pesquisa (interpretações, hipóteses, rotas) orientam, mas nunca passam por cima dos itens 1 e 2.

## Entrega

Texto simples, pronto para colar no Word ou Google Docs (sem negrito, sem emojis), com linha em branco entre blocos. Inclua só as peças que o brief pede.

Vídeo:

```
H1:
[hook]

corpo:
[frase/bloco]

[frase/bloco]

CTA:
[cta]

Legenda: [se pedida]
Título: [se aplicável]
Botão: [se aplicável]

Palavras faladas: [n] | Locução estimada: [s] s
```

Texto: primeira linha (hook), corpo, CTA, título e botão quando aplicáveis.

Depois da copy, separado:

- **Hooks alternativos**: 4 ou 5, para fechar 5–6 ganchos sobre o mesmo body (o padrão da etapa 3; se o Thom pedir outra quantidade, vale o pedido). Abordagens de fato diferentes, não troca de sinônimo: 5 distintos bastam, não force o sexto. Cada um cabe na duração e respeita as mesmas restrições e claims.
  - Se a variável do teste no brief é o gancho: conceito, argumento, body, oferta e CTA ficam iguais. Hook que pede outra ponte vai marcado como "teste de abertura completa", com a ponte junto.
  - Se a variável é outra: entregue os hooks como banco de alternativas, separados, e lembre que o gancho fica constante no teste.
- **Mapa da copy**: o resumo do passo 0
- **Pendências**: todos os `[FALTA]` e `[PROVA]`
- **Decisões**: o que a skill assumiu (nível de consciência inferido, nome chiclete sugerido, exceções de oralidade usadas, aba mapeada pelo sentido) e de onde veio cada decisão do autor (pedido, brief ou planilha)

## Manutenção

A pesquisa muda com frequência; a atualização roda sozinha no começo de toda execução. Para rodar só a auditoria, sem atualizar: `python scripts/auditar_spy.py`. Detalhes na seção 6 de `references/ponte-spy.md`. No Windows, o que foi adaptado está em `windows/LEIA-ME.md`.
