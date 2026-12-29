<div align="center">

# YouTube Downloader

_Programa para baixar vídeos e playlists do YouTube em MP4 ou M4A._

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![yt-dlp](https://img.shields.io/badge/yt--dlp-FF0000?style=for-the-badge&logo=youtube&logoColor=white)
![FFmpeg](https://img.shields.io/badge/FFmpeg-007808?style=for-the-badge&logo=ffmpeg&logoColor=white)
[![Licença MIT](https://img.shields.io/badge/licen%C3%A7a-MIT-green?style=for-the-badge)](LICENSE)

[🇺🇸 English](README.md) | 🇧🇷 Português

</div>

## Sobre

Uma interface gráfica para baixar vídeos individuais e playlists do YouTube com
o `yt-dlp`. O projeto inclui uma interface desktop local feita com
Tkinter/CustomTkinter e pode ser empacotado como um único executável para
Windows.

![Janela do programa, com os links, as opções de formato e o botão de iniciar os downloads](docs/capa.webp)

## Funcionalidades

- **Interface gráfica**: cole vários links e acompanhe o progresso em uma
janela nativa do Windows.
- **Dois idiomas**: alterne a interface entre inglês e português pelos
botões com as bandeiras. O aplicativo abre em inglês.
- **Carregamento automático de links**: importa os links do `links.txt`,
quando ele existe.
- **Pasta de destino**: escolha qualquer pasta pela interface.
- **Seleção de formato**: baixe vídeos em `.mp4` ou áudio direto em `.m4a`.
- **Capa no áudio**: incorpora a miniatura do vídeo como capa do M4A.
- **Organização automática de playlists**: salva as playlists em subpastas
com o nome da playlist e numera as faixas.
- **Downloads simultâneos**: processa até três links ao mesmo tempo.
- **Executável independente**: pode ser distribuído como um único `.exe` com
o FFmpeg incluído.

## Instalação

### Pré-requisitos

#### 1. Python 3.15+

Verifique se o Python está instalado no seu sistema.

#### 2. FFmpeg (obrigatório)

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

### Passo a passo

1. Clone ou baixe este repositório:

```bash
git clone https://github.com/davi-furtado/youtube-downloader.git
cd youtube-downloader
```

2. Instale as dependências do Python:

```bash
uv sync
```

### Com Docker

Em vez dos passos acima, com o [Docker](https://docs.docker.com/get-started/get-docker/) instalado, rode na pasta do projeto:

```bash
docker build -t youtube-downloader .
docker run --rm -it -v "${PWD}/downloads:/app/downloads" youtube-downloader
```

Só a versão de terminal roda no Docker, e a imagem já traz o FFmpeg. Aceite a pasta de saída padrão, para os arquivos ficarem em `downloads`. Para usar `links.txt` ou `cookies.txt`, crie o arquivo antes e acrescente `-v "${PWD}/links.txt:/app/links.txt"` ou `-v "${PWD}/cookies.txt:/app/cookies.txt"`.

## Como usar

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

### Cookies de autenticação

Você pode exportar seus cookies do YouTube em um arquivo `cookies.txt` no
formato Netscape e colocá-lo na mesma pasta do `main.py`. O arquivo deve conter
a exportação completa dos cookies, não apenas o valor de `LOGIN_INFO`. Se o
`cookies.txt` não existir, o programa usa automaticamente o perfil padrão do
Chrome por meio do `yt-dlp`. Se o Chrome estiver aberto e o banco de cookies
estiver bloqueado, feche o Chrome antes de executar o programa.

Se um vídeo não puder ser baixado, o `yt-dlp` informa o erro e continua com o
próximo vídeo.

### Estrutura dos arquivos baixados

Os arquivos baixados são organizados assim:

- **Vídeos individuais:**
  `{pasta_escolhida}/{titulo_do_video}.{ext}`
- **Playlists:**
  `{pasta_escolhida}/{titulo_da_playlist}/{numero_da_faixa}. {titulo_do_video}.{ext}`

Os arquivos de áudio usam o formato `.m4a` e incluem a miniatura do vídeo como
capa.

## Desenvolvimento

### Empacotando o executável

No Windows, execute:

```powershell
uv run pyinstaller --noconsole --onefile --clean --collect-all customtkinter --add-binary "C:\path\to\ffmpeg.exe;." interface.py
```

O executável é gerado em `dist\interface.exe`. As pastas `build\` e `dist\`
estão listadas no `.gitignore`.

### Estrutura

Gerada com o [PyleTree](https://github.com/davi-furtado/pyletree) (`pyletree -git -d -n`); os comentários foram acrescentados à mão:

```text
youtube-downloader/
├── docs/
│   └── capa.webp
├── .dockerignore
├── .editorconfig
├── .gitignore
├── .python-version
├── Dockerfile    # imagem Docker
├── flags.py      # bandeiras desenhadas para a escolha do idioma
├── i18n.py       # textos em português e inglês
├── interface.py  # interface gráfica
├── LICENSE
├── main.py       # download pelo terminal
├── pt.md
├── pyproject.toml
├── README.md     # este README em inglês
└── uv.lock
```

## Histórico de versões

Ainda não há versões publicadas. Todas as mudanças estão no [histórico de commits](https://github.com/davi-furtado/youtube-downloader/commits/main).

## Como contribuir

Encontrou um erro ou tem uma ideia? Abra uma [issue](https://github.com/davi-furtado/youtube-downloader/issues). Para enviar uma mudança:

1. Faça um [fork](https://github.com/davi-furtado/youtube-downloader/fork) do repositório.
2. Crie um branch: `git checkout -b minha-mudanca`.
3. Faça o commit: `git commit -m "Descreva a mudança"`.
4. Envie o branch: `git push origin minha-mudanca`.
5. Abra um pull request.

## Autores

- [Davi Reis Furtado](https://github.com/davi-furtado)

## Licença

Distribuído sob a licença MIT. Veja o arquivo [LICENSE](LICENSE).
