# YouTube Downloader

[🇺🇸 English](README.md) | 🇧🇷 Português

Uma interface gráfica para baixar vídeos individuais e playlists do YouTube com
o `yt-dlp`. O projeto inclui uma interface desktop local feita com
Tkinter/CustomTkinter e pode ser empacotado como um único executável para
Windows.

## 🚀 Funcionalidades

- 🖥️ **Interface gráfica**: cole vários links e acompanhe o progresso em uma
janela nativa do Windows.
- 🌐 **Dois idiomas**: alterne a interface entre inglês e português pelos
botões com as bandeiras. O aplicativo abre em inglês.
- 📄 **Carregamento automático de links**: importa os links do `links.txt`,
quando ele existe.
- 📁 **Pasta de destino**: escolha qualquer pasta pela interface.
- 🎬 **Seleção de formato**: baixe vídeos em `.mp4` ou áudio direto em `.m4a`.
- 🖼️ **Capa no áudio**: incorpora a miniatura do vídeo como capa do M4A.
- 🗂️ **Organização automática de playlists**: salva as playlists em subpastas
com o nome da playlist e numera as faixas.
- ⚡ **Downloads simultâneos**: processa até três links ao mesmo tempo.
- 📦 **Executável independente**: pode ser distribuído como um único `.exe` com
o FFmpeg incluído.

## 🛠️ Pré-requisitos

### 1. Python 3.15+

Verifique se o Python está instalado no seu sistema.

### 2. FFmpeg (obrigatório)

O `yt-dlp` precisa do **FFmpeg** para unir os fluxos de vídeo e áudio em alta
qualidade e para incorporar miniaturas nos arquivos de áudio. Os downloads de
áudio usam M4A diretamente e não convertem para MP3.

Para downloads autenticados, o script usa o `cookies.txt` no formato de cookies
Netscape quando esse arquivo existe. Caso contrário, lê os cookies do perfil
padrão do Chrome. Pode ser necessário fechar o Chrome para que o `yt-dlp`
consiga copiar o banco de cookies.

- **Windows (via Winget):**
  ```powershell
  winget install FFmpeg
  ```
- **Linux (Ubuntu/Debian):**
  ```bash
  sudo apt update && sudo apt install ffmpeg
  ```
- **macOS (via Homebrew):**
  ```bash
  brew install ffmpeg
  ```

## 📦 Instalação

1. Clone ou baixe este repositório:

```bash
git clone https://github.com/davi-furtado/youtube-downloader.git
cd youtube-downloader
```

2. Instale as dependências do Python:

```bash
uv sync
```

## 🖥️ Uso

### Interface gráfica

Execute a interface durante o desenvolvimento:

```powershell
uv run interface.py
```

Adicione os links na caixa de texto, escolha o formato e a pasta de destino e
clique em **Iniciar downloads**.

### Usando um arquivo `links.txt`

1. Crie um arquivo chamado `links.txt` na mesma pasta do script.
2. Adicione os links do YouTube (um por linha):

```text
https://www.youtube.com/watch?v=EXAMPLE1
https://www.youtube.com/playlist?list=EXAMPLE2
```

3. Execute a interface:

```powershell
uv run interface.py
```

Os links também podem ser fornecidos ao script antigo `main.py`, que funciona
no terminal e pergunta o idioma ao iniciar:

```powershell
uv run main.py
```

## Empacotando o executável

No Windows, execute:

```powershell
uv run pyinstaller --noconsole --onefile --clean --collect-all customtkinter --add-binary "C:\path\to\ffmpeg.exe;." interface.py
```

O executável é gerado em `dist\interface.exe`. As pastas `build\` e `dist\`
estão listadas no `.gitignore`.

### Cookies de autenticação

Você pode exportar seus cookies do YouTube em um arquivo `cookies.txt` no
formato Netscape e colocá-lo na mesma pasta do `main.py`. O arquivo deve conter
a exportação completa dos cookies, não apenas o valor de `LOGIN_INFO`. Se o
`cookies.txt` não existir, o programa usa automaticamente o perfil padrão do
Chrome por meio do `yt-dlp`. Se o Chrome estiver aberto e o banco de cookies
estiver bloqueado, feche o Chrome antes de executar o programa.

Se um vídeo não puder ser baixado, o `yt-dlp` informa o erro e continua com o
próximo vídeo.

## 📂 Estrutura dos arquivos baixados

Os arquivos baixados são organizados assim:

- **Vídeos individuais:**
  `{pasta_escolhida}/{titulo_do_video}.{ext}`
- **Playlists:**
  `{pasta_escolhida}/{titulo_da_playlist}/{numero_da_faixa}. {titulo_do_video}.{ext}`

Os arquivos de áudio usam o formato `.m4a` e incluem a miniatura do vídeo como
capa.

## 📜 Licença

Este projeto é distribuído sob a _Licença MIT_. Veja o arquivo
[LICENSE](LICENSE) para mais detalhes.
