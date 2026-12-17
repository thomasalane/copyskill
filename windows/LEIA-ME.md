# Pesquisa no Windows

A skill de pesquisa (`Oseias623/arquiteto-de-pesquisa`) foi escrita para Mac. Esta pasta guarda o que faz ela rodar no Windows **sem editar o repositório dela**, para o `git pull` continuar limpo.

## O que foi preparado (notebook do Thom, 2026-12-17)

| Item | Onde | Por quê |
| --- | --- | --- |
| `python3.exe` | cópia de `python.exe` em `%LOCALAPPDATA%\Programs\Python\Python312` | Scripts e agentes chamam `python3`; no Windows ele caía no atalho da Microsoft Store |
| `yt-dlp[default,curl-cffi]`, `openpyxl` | pip (Python 3.12) | Comentários do YouTube e TikTok, vídeos da Meta, planilha |
| Pasta `%APPDATA%\Python\Python312\Scripts` no PATH do usuário | registro | É onde o pip pôs o `yt-dlp.exe` |
| Variável de usuário `PYTHONUTF8=1` | registro | Sem ela o Python usa cp1252 no Windows: quebra ao imprimir emoji e lê errado arquivo UTF-8 aberto sem `encoding` |
| whisper.cpp `b5907` (`whisper-bin-x64.zip`, SHA-256 conferido) | `~/.local/whisper.cpp`, no PATH do usuário | Transcrição |
| Modelo `ggml-small.bin` (SHA-256 conferido) | `~/.cache/whisper-cpp/` | Caminho que o `transcrever.py` procura |
| Atalhos `sysctl` e `gcloud` | `atalhos/` (pacote `pesquisa-windows-atalhos`, via pip) | `transcrever.py` chama `sysctl -n hw.physicalcpu`; `subir_drive.py` chama `gcloud` sem shell e o Windows só acha `.exe` |
| Google Chrome + variável de usuário `CHROME` | winget | `varrer_meta.mjs` e `prints_biblioteca.mjs` procuram o Chrome no caminho do Mac se `CHROME` não vier |
| Google Cloud SDK | winget | Subir planilha e vídeos no Drive |
| MCP `playwright-pesquisa` (escopo local do repositório) | `claude mcp add-json -s local` | Navegador logado com perfil fixo `C:\Users\thomh\.playwright-pesquisa`. No Windows o `npx` precisa de `cmd /c` |
| `.claude/settings.local.json` e `CLAUDE.local.md` no repositório de pesquisa | fora do Git | Desligam o plugin `playwright` só ali (outro perfil, sem login) e avisam o agente que a máquina é Windows |

## Reinstalar os atalhos

```bat
python -m pip install "%USERPROFILE%\.claude\skills\escrita-copy\windows\atalhos"
```

## Manual (só o Thom faz)

- Login no Facebook, no Reddit e no TikTok no perfil do navegador da pesquisa: feche o Chrome e abra com `chrome.exe --user-data-dir=C:\Users\thomh\.playwright-pesquisa`.
- `gcloud auth login --enable-gdrive-access` com a conta editora da pasta do Drive.
- Opcional: app do Reddit para coletar por API. Os valores vão no `.env` do repositório de pesquisa, nunca no chat.
