# escrita-copy

Skill para o Claude Code que vai do produto ao anúncio: pesquisa, brief e copy de resposta direta.

1. **Pesquisa:** anúncios da Biblioteca da Meta, concorrentes, transcrições e voz do cliente (YouTube, TikTok, Reddit), entregues numa planilha.
2. **Brief:** montado com a pesquisa e com as escolhas do autor.
3. **Escrita:** hook, body, CTA e revisão.

## Instalar

```sh
git clone https://github.com/thomasalane/escrita-copy.git ~/.claude/skills/escrita-copy
```

A pesquisa precisa de algumas ferramentas e logins. Veja [pesquisa/README.md](pesquisa/README.md) e, no Windows, [windows/LEIA-ME.md](windows/LEIA-ME.md).

## Usar

Em qualquer pasta, no Claude Code: `/escrita-copy` e o produto (nome, link, país, idioma, dor e modelo de venda).

## O que tem aqui

| Pasta | Conteúdo |
|---|---|
| `SKILL.md`, `references/` | Roteiro e fórmulas da escrita, e a ponte com a pesquisa |
| `pesquisa/` | Skill de pesquisa de [Oseias623](https://github.com/Oseias623/arquiteto-de-pesquisa), licença MIT ([LICENSE](pesquisa/LICENSE)) |
| `scripts/` | Atualiza `pesquisa/` a partir do original e avisa o que mudou |
| `windows/` | Adaptações para rodar a pesquisa no Windows |

## Créditos

Tudo em `pesquisa/` é de Oseias623, copiado do repositório original sem alterações, sob a licença MIT.
