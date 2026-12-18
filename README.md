# copyskill

Skill para o Claude Code que vai do produto ao anúncio escrito. Você informa o produto; ela pesquisa o mercado, monta o brief e escreve a copy de resposta direta.

| Etapa | O que ela faz | O que você recebe |
|---|---|---|
| 1. Pesquisa | Lê a Biblioteca de Anúncios da Meta, os concorrentes e a voz do cliente no YouTube, TikTok e Reddit. Transcreve os anúncios de referência | Planilha do Excel com 3 rotas sugeridas |
| 2. Brief | Junta a pesquisa com as suas escolhas | Brief de um anúncio em Word |
| 3. Copy | Escreve hook, body e CTA, e revisa | Só a copy, em Word, pronta para revisar e entregar; aberturas extras se você pedir. Pendências e riscos de reprovação vêm no chat. Cada passo da escrita é conferido por dentro antes do Word sair |

Ela para duas vezes, porque a decisão é sua:

- **Depois da pesquisa:** pergunta rota, conceito, promessa, formato e produção, uma coisa de cada vez. A cada resposta, opina com base na pesquisa e sugere variações.
- **Depois do brief:** espera você ler e aprovar antes de escrever a copy.

Brief e copy saem no idioma do anúncio. Se não for português, vem também uma tradução em português para você ler. Ela não inventa prova, número nem depoimento. O que falta sai marcado como `[FALTA: ...]` ou `[PROVA: ...]`.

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

Já tem a pesquisa ou o brief? Peça só a etapa que falta, por exemplo: `/copyskill A pesquisa já está pronta, vamos para as escolhas` ou `/copyskill O brief [nome] está aprovado, escreve a copy`.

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

Toda vez que a skill roda, ela confere se o [repositório original da pesquisa](https://github.com/Oseias623/arquiteto-de-pesquisa) tem versão nova, junta as mudanças em `pesquisa/` e avisa se alguma afeta a escrita.

## Seus dados

Tudo roda no seu computador. Vídeos, transcrições e dados coletados ficam em `~/pesquisas/<produto>/`, fora deste repositório. No navegador, a pesquisa só lê: não curte, não segue e não comenta.

## O que tem aqui

| Pasta | Conteúdo |
|---|---|
| `SKILL.md`, `references/` | Roteiro, fórmulas da escrita e a ponte com a pesquisa |
| `pesquisa/` | Skill de pesquisa, copiada do original sem alterações |
| `scripts/` | Atualiza `pesquisa/` e avisa o que mudou |
| `windows/` | Adaptações para rodar a pesquisa no Windows |

## Créditos

Tudo em `pesquisa/` é de [Oseias623](https://github.com/Oseias623/arquiteto-de-pesquisa), sob a [licença MIT](pesquisa/LICENSE).
