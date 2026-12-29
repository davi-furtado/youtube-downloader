<div align="center">

# YouTube Downloader

_Desktop app to download YouTube videos and playlists as MP4 or M4A._

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![yt-dlp](https://img.shields.io/badge/yt--dlp-FF0000?style=for-the-badge&logo=youtube&logoColor=white)
![FFmpeg](https://img.shields.io/badge/FFmpeg-007808?style=for-the-badge&logo=ffmpeg&logoColor=white)
[![License MIT](https://img.shields.io/badge/license-MIT-green?style=for-the-badge)](LICENSE)

🇺🇸 English | [🇧🇷 Português](pt.md)

</div>

## About

A graphical interface for downloading individual YouTube videos and playlists
with `yt-dlp`. The project includes a local desktop interface built with
Tkinter/CustomTkinter and can be packaged as a single Windows executable.

![Program window, with the links, the format options and the button to start the downloads](docs/capa.webp)

## Features

- **Graphical interface**: Paste multiple links and track progress in a
native Windows window.
- **Two languages**: Switch the interface between English and Portuguese
with the flag buttons.
- **Automatic link loading**: Imports links from `links.txt`, when present.
- **Output directory**: Choose any directory through the interface.
- **Format selection**: Download videos as `.mp4` or audio directly as
`.m4a`.
- **Audio Cover Art**: Embeds the video's thumbnail as the M4A cover.
- **Automatic Playlist Organization**: Saves playlists into dedicated
subfolders named after the playlist with track numbering.
- **Concurrent downloads**: Processes up to three links simultaneously.
- **Standalone executable**: Can be distributed as a single `.exe` with
FFmpeg included.

## Installation

### Prerequisites

#### 1. Python 3.15+

Make sure you have Python installed on your system.

#### 2. FFmpeg (Required)

`yt-dlp` requires **FFmpeg** to merge high-quality video and audio streams and
to embed thumbnails in audio files. Audio downloads use M4A directly and do not
convert to MP3.

For authenticated downloads, the script uses `cookies.txt` in the Netscape
cookie format when that file exists. Otherwise, it reads cookies from the
default Chrome profile. Chrome may need to be closed so `yt-dlp` can copy its
cookie database.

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

### Steps

1. Clone or download this repository:

```bash
git clone https://github.com/davi-furtado/youtube-downloader.git
cd youtube-downloader
```

2. Install the required Python dependencies:

```bash
uv sync
```

### With Docker

Instead of the steps above, with [Docker](https://docs.docker.com/get-started/get-docker/) installed, run this in the project folder:

```bash
docker build -t youtube-downloader .
docker run --rm -it -v "${PWD}/downloads:/app/downloads" youtube-downloader
```

Only the terminal version runs in Docker, and the image already has FFmpeg. Accept the default output folder so the files land in `downloads`. To use `links.txt` or `cookies.txt`, create the file first and add `-v "${PWD}/links.txt:/app/links.txt"` or `-v "${PWD}/cookies.txt:/app/cookies.txt"`.

## Usage

### Graphical interface

Run the interface during development:

```powershell
uv run interface.py
```

Add links directly to the text box, choose the format and output directory, and
click **Start downloads**.

### Using a `links.txt` file

1. Create a file named `links.txt` in the same directory as the script.
2. Add YouTube links (one per line):

```text
https://www.youtube.com/watch?v=EXAMPLE1
https://www.youtube.com/playlist?list=EXAMPLE2
```

3. Run the interface:

```powershell
uv run interface.py
```

Links can also be provided to the legacy `main.py` script, which asks for the
language when it starts:

```powershell
uv run main.py
```

### Authentication Cookies

You can export your YouTube cookies as a Netscape-format `cookies.txt` and put
it in the same directory as `main.py`. The file must contain the complete
cookie export, not just the value of `LOGIN_INFO`. If `cookies.txt` is absent,
the downloader uses the default Chrome profile automatically through `yt-dlp`.
If Chrome is open and its cookie database is locked, close Chrome before
running the downloader.

If a video cannot be downloaded, `yt-dlp` reports the error and continues with
the next video.

### Output File Structure

Downloaded files will be organized as follows:

- **Single Videos:**
  `{chosen_directory}/{video_title}.{ext}`
- **Playlists:**
  `{chosen_directory}/{playlist_title}/{track_number}. {video_title}.{ext}`

Audio files use the `.m4a` format and include the video's thumbnail as cover art.

## Development

### Packaging the executable

On Windows, run:

```powershell
uv run pyinstaller --noconsole --onefile --clean --collect-all customtkinter --add-binary "C:\path\to\ffmpeg.exe;." interface.py
```

The generated executable is placed at `dist\interface.exe`. The `build\` and
`dist\` directories are listed in `.gitignore`.

### Structure

Generated with [PyleTree](https://github.com/davi-furtado/pyletree) (`pyletree -git -d -n`); the comments were added by hand:

```text
youtube-downloader/
├── docs/
│   └── capa.webp
├── .dockerignore
├── .editorconfig
├── .gitattributes
├── .gitignore
├── .python-version
├── Dockerfile    # Docker image
├── flags.py      # flags drawn for the language choice
├── i18n.py       # texts in Portuguese and English
├── interface.py  # graphical interface
├── LICENSE
├── main.py       # download from the terminal
├── pt.md         # this README in Portuguese
├── pyproject.toml
├── README.md
└── uv.lock
```

## Release history

There are no published releases yet. Every change is in the [commit history](https://github.com/davi-furtado/youtube-downloader/commits/main).

## Contributing

Found a bug or have an idea? Open an [issue](https://github.com/davi-furtado/youtube-downloader/issues). To send a change:

1. [Fork](https://github.com/davi-furtado/youtube-downloader/fork) the repository.
2. Create a branch: `git checkout -b my-change`.
3. Commit your change: `git commit -m "Describe the change"`.
4. Push the branch: `git push origin my-change`.
5. Open a pull request.

## Authors

- [Davi Reis Furtado](https://github.com/davi-furtado)

## License

Distributed under the MIT license. See the [LICENSE](LICENSE) file.
