---
name: escrita-copy
description: Escreve copy de resposta direta (anúncios DTC em vídeo ou texto) a partir do brief e da planilha da skill de pesquisa, passando por hook, body, CTA e revisão. Use na etapa 3, de escrita, quando a pesquisa e o brief já estiverem prontos. Antes de escrever, sempre checa se o repositório da skill de pesquisa tem atualização, faz git pull e audita a integração.
---

# Escrita de Copy

Esta skill atua na etapa 3: **escrever o anúncio**. A pesquisa (etapa 1, planilha) e o brief (etapa 2) chegam prontos da skill de pesquisa `pesquisa-produto-automatica`. A skill não refaz pesquisa; ela transforma a pesquisa em texto e entrega para revisão manual.

Fora do escopo: advertorial e VSL completa.

## Repositório de pesquisa

A skill de pesquisa vive no repositório `Oseias623/arquiteto-de-pesquisa`, clonado em `~/arquiteto-de-pesquisa` (outro caminho: variável `ARQUITETO_PESQUISA`). A pesquisa roda com o Claude Code aberto dentro dessa pasta e grava planilha e brief em `pesquisas/<produto>/`. Procure as entradas lá quando o Thom não as colar no pedido. No Windows, o que foi adaptado para a pesquisa rodar está em `windows/LEIA-ME.md`.

## Entradas

- **Brief** (etapa 2, em inglês, Psychology → Production → CTA): público, consciência, ideia central, evidências, objeção, claims sustentados, avatar, formato, referência visual, teste e destino.
- **Planilha de pesquisa** (etapa 1): produto, voz do cliente, públicos e consciência, termos do nicho, banco de ganchos, transcrições, oferta e destino.

Como cada campo do brief e cada aba da planilha entram na escrita, e o que é decisão, fato ou sugestão: `references/ponte-spy.md`. Leia antes do passo 0.

**Pré-condição:** conceito, formato e produção precisam ser escolha do autor, registrada no pedido atual, no brief ou na planilha. Se algum estiver pendente, ou se o anúncio tiver alguém falando e não estiver definido quem, pergunte ao Thom só o que falta. Onde procurar e o que conta como pendente: seção 1 de `references/ponte-spy.md`.

Se faltar outra coisa, escreva mesmo assim, marque no texto `[FALTA: ...]` ou `[PROVA: ...]` e liste na entrega. **Nunca invente** prova, número, depoimento, resultado, nome de pessoa ou especialista, prazo ou oferta. A regra completa de sustentação está em `references/estrutura-body.md`.

## Idioma

A copy sai no idioma do anúncio: o que o Thom pedir; senão, o definido na pesquisa; na dúvida, pergunte. Mapa da copy, pendências e decisões saem em português.

## Processo (ordem fixa)

Antes do passo 0, em toda execução, **atualize a pesquisa**: rode `python scripts/atualizar_pesquisa.py` a partir da pasta desta skill (`python3` fora do Windows). O script faz `git fetch`, traz as mudanças com `git pull --ff-only` quando o repositório está atrás e sem alteração local, e roda a auditoria da ponte. Pela saída:

- **0**: siga. Se a auditoria disser que a versão auditada pode subir, troque a linha **Versão auditada** de `references/ponte-spy.md` pelo hash indicado e faça commit e push no repositório desta skill.
- **1**: a pesquisa mudou em arquivos que a ponte usa. Leia as mudanças, ajuste a ponte conforme a seção 6 de `references/ponte-spy.md` e só então troque a versão auditada (commit e push). Se o ajuste não couber agora, avise o Thom em uma linha antes de escrever.
- **2**: não deu para checar ou atualizar (sem rede, repositório ausente, alteração local, histórico divergente). Avise o Thom em uma linha, siga com a versão local e registre em **Decisões**.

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

A skill de pesquisa é de terceiros e muda com frequência. A atualização e a auditoria rodam no início de toda execução (ver Processo). Para rodar só a auditoria, sem `git pull`: `python scripts/auditar_spy.py CAMINHO/DO/arquiteto-de-pesquisa`. Detalhes na seção 6 de `references/ponte-spy.md`.
