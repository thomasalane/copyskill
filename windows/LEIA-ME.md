# Pesquisa no Windows

A skill de pesquisa (`Oseias623/arquiteto-de-pesquisa`, incluída em `pesquisa/`) foi escrita para Mac. Esta pasta guarda o que faz ela rodar no Windows **sem editar os arquivos dela**, para as atualizações do original entrarem sem conflito.

## O que foi preparado (notebook do Thom, 2026-12-17)

| Item | Onde | Por quê |
| --- | --- | --- |
| `python3.exe` | cópia de `python.exe` em `%LOCALAPPDATA%\Programs\Python\Python312` | Scripts e agentes chamam `python3`; no Windows ele caía no atalho da Microsoft Store |
| `yt-dlp[default,curl-cffi]`, `openpyxl`, `python-docx` | pip (Python 3.12) | Comentários do YouTube e TikTok, vídeos da Meta, planilha, brief e copy em Word (`scripts/gerar_docx.py`) |
| Pasta `%APPDATA%\Python\Python312\Scripts` no PATH do usuário | registro | É onde o pip pôs o `yt-dlp.exe` |
| Variável de usuário `PYTHONUTF8=1` | registro | Sem ela o Python usa cp1252 no Windows: quebra ao imprimir emoji e lê errado arquivo UTF-8 aberto sem `encoding` |
| whisper.cpp `b5907` (`whisper-bin-x64.zip`, SHA-256 conferido) | `~/.local/whisper.cpp`, no PATH do usuário | Transcrição |
| Modelo `ggml-small.bin` (SHA-256 conferido) | `~/.cache/whisper-cpp/` | Caminho que o `transcrever.py` procura |
| Atalhos `sysctl` e `gcloud` | `atalhos/` (pacote `pesquisa-windows-atalhos`, via pip) | `transcrever.py` chama `sysctl -n hw.physicalcpu`; `subir_drive.py` chama `gcloud` sem shell e o Windows só acha `.exe` |
| Google Chrome + variável de usuário `CHROME` | winget | `varrer_meta.mjs` e `prints_biblioteca.mjs` procuram o Chrome no caminho do Mac se `CHROME` não vier |
| Google Cloud SDK | winget | Subir planilha e vídeos no Drive |
| MCP `playwright-pesquisa` (escopo do usuário, vale em qualquer pasta) | `claude mcp add-json -s user` | Navegador logado com perfil fixo `%USERPROFILE%\.playwright-pesquisa` (`--user-data-dir`). Arquivos temporários vão para `%USERPROFILE%\pesquisas\.navegador` (`--output-dir`), não para a pasta aberta. Roda o `cli.js` de `npm install -g @playwright/mcp` com `node`: abre em menos de 1 s, enquanto `npx ...@latest` consulta a internet a cada abertura e pode estourar o tempo |
| `%APPDATA%\yt-dlp\config.txt` com `--ignore-no-formats-error` e `--js-runtimes node` | arquivo de configuração do yt-dlp | O YouTube às vezes pede login no player ("Sign in to confirm you're not a bot") e o yt-dlp desistia do vídeo inteiro. Com a primeira opção ele lê os comentários assim mesmo. Baixar o vídeo ainda pode falhar nesses casos |

## Reinstalar os atalhos

```bat
python -m pip install "%USERPROFILE%\.claude\skills\copyskill\windows\atalhos"
```

## Manual (só o Thom faz)

- Login no Facebook, no Reddit e no TikTok no perfil do navegador da pesquisa: feche o Chrome e abra com `chrome.exe --user-data-dir=%USERPROFILE%\.playwright-pesquisa`.
- `gcloud auth login --enable-gdrive-access` com a conta editora da pasta do Drive.
- Opcional: app do Reddit para coletar por API. Copie `pesquisa/.env.example` para `pesquisa/.env` e preencha lá. O Git ignora esse arquivo; nunca cole os valores no chat.
