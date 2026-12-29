# Command-line version (main.py). The graphical interface needs a desktop.
FROM python:3.15-slim
RUN apt-get update \
  && apt-get install -y --no-install-recommends ffmpeg \
  && rm -rf /var/lib/apt/lists/*
COPY --from=ghcr.io/astral-sh/uv:0.14 /uv /usr/local/bin/
ENV UV_LINK_MODE=copy UV_PYTHON_DOWNLOADS=never PYTHONUNBUFFERED=1
WORKDIR /app
COPY pyproject.toml uv.lock ./
RUN uv sync --frozen --no-dev --no-install-project
ENV PATH="/app/.venv/bin:$PATH"
COPY . .
# There is no Chrome here to read cookies from: start with an empty cookies.txt,
# which can be replaced by mounting a real one.
RUN echo "# Netscape HTTP Cookie File" > cookies.txt \
  && mkdir -p downloads \
  && useradd --create-home app \
  && chown app /app cookies.txt downloads
USER app
CMD ["python", "main.py"]
