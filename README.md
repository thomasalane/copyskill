# copyskill

Skill para o Claude Code que vai do produto ao anúncio escrito. Você informa o produto; ela pesquisa o mercado, monta um brief geral do produto e escreve quantas copies de resposta direta você quiser.

| Etapa | O que ela faz | O que você recebe |
|---|---|---|
| 1. Pesquisa | Lê a Biblioteca de Anúncios da Meta, os concorrentes e a voz do cliente no YouTube, TikTok e Reddit. Transcreve os anúncios de referência | Planilha do Excel com 3 rotas sugeridas |
| 2. Brief geral | Resume o que vale para qualquer anúncio do produto: público, consciência, evidências, objeções, promessas com origem, destino | Brief do produto em Word, feito uma vez |
| 3. Cada copy | Faz as escolhas com você, resume tudo num mini brief no chat, escreve hook, body, CTA e briefing de edição, revisa e ajusta com a sua revisão | A copy com o briefing de edição, em Word, pronta para entregar; aberturas extras se você pedir. Pendências vêm no chat. Quer saber se o anúncio pode ser reprovado na plataforma? Peça `/copyskill Confere a reprovação da Copy [número]`. Cada passo da escrita é conferido por dentro antes do Word sair |

A decisão é sua em cada parada:

- **Depois do brief geral:** espera você ler e aprovar.
- **Nas escolhas da copy:** na primeira, pergunta rota, big idea, promessa, formato e produção, uma coisa de cada vez, com opinião. Nas próximas, pergunta o que você quer mudar, opina sobre a sua ideia e não exclui nada.
- **Depois do mini brief:** mostra as 3 melhores aberturas para você escolher e espera o seu "aprovado" para escrever.
- **Depois da copy:** pergunta o que você gostou e o que não gostou, ajusta até você aprovar e guarda isso para as próximas copies.

Brief geral e copy saem no idioma do anúncio. Se não for português, vem também uma tradução em português para você ler. Ela não inventa prova, número nem depoimento. O que falta sai marcado como `[FALTA: ...]` ou `[PROVA: ...]`.

## Usar

Abra o Claude Code na pasta em que você quer receber os arquivos e mande:

```
/copyskill Pesquisa o produto [nome exato] ([link da página oficial]).
País: [país]
Idioma dos anúncios: [idioma]
Dor ou desejo principal: [dor]
Modelo de venda: [loja própria da marca / infoproduto / afiliado]
Entrega: só nesta pasta, não envie para o Drive
```

Já tem a pesquisa ou o brief geral? Peça só a etapa que falta, por exemplo: `/copyskill A pesquisa do [produto] já está pronta, faz o brief geral` ou `/copyskill Quero fazer outra copy do [produto]`.

## Instalar

Baixe na pasta de skills do Claude Code:

```sh
git clone https://github.com/thomasalane/copyskill.git ~/.claude/skills/copyskill
```

A escrita precisa só de Python 3 com `python-docx` (`pip install python-docx`), para gerar os arquivos Word. A pesquisa precisa também de:

- **Ferramentas:** Git, Python 3, Node 22 ou mais novo, Google Chrome, `ffmpeg`, `yt-dlp` e, para transcrever, `whisper.cpp`.
- **Navegador da pesquisa:** Playwright MCP com o nome `playwright-pesquisa` e um perfil só dele, logado no Facebook, no Reddit e no TikTok com as suas contas.
- **Opcional:** `gcloud`, só para enviar a planilha ao Google Drive.

Passo a passo: [pesquisa/README.md](pesquisa/README.md) e, no Windows, [windows/LEIA-ME.md](windows/LEIA-ME.md). Se preferir, peça ao próprio Claude Code para ler esses arquivos e instalar com você.

## Atualização da pesquisa

A pesquisa não se atualiza sozinha: você trabalha sempre na versão instalada. Quando quiser, peça `/copyskill vê se a pesquisa tem novidade`. A skill mostra o que mudou em linguagem simples, diz se atrapalha o processo e só traz se você concordar.

## Seus dados

Tudo roda no seu computador. Vídeos, transcrições e dados coletados ficam em `~/pesquisas/<produto>/`, fora deste repositório. No navegador, a pesquisa só lê: não curte, não segue e não comenta.

## O que tem aqui

| Pasta | Conteúdo |
|---|---|
| `SKILL.md`, `references/` | Roteiro, fórmulas da escrita e a ponte com a pesquisa |
| `pesquisa/` | Skill de pesquisa, sem alterações |
| `scripts/` | Gera os Word com as travas, confere as novidades da pesquisa e as traz quando você pede |
| `windows/` | Adaptações para rodar a pesquisa no Windows |

## Créditos

A pesquisa em `pesquisa/` foi baseada no trabalho de [Oseias623](https://github.com/Oseias623/arquiteto-de-pesquisa), sob a [licença MIT](pesquisa/LICENSE).
