FROM debian:bookworm-slim

# Installeer ca-certificates (en evt. build/runtime libs indien nodig) en ruim cache op
RUN apt-get update \
    && apt-get install -y --no-install-recommends ca-certificates \
    && rm -rf /var/lib/apt/lists/*

# Zet werkdirectory meteen op de juiste plek
WORKDIR /usr/src/rekenspel

# Haal uv en uvx op
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

# Zorg dat uv een Python-versie kan downloaden en kopieer links veilig
ENV UV_PYTHON_DOWNLOADS=automatic \
    UV_LINK_MODE=copy

# Installeer eerst enkel de dependencies (goede layer caching)
COPY pyproject.toml uv.lock ./
RUN uv sync --frozen --no-install-project --no-dev

# Kopieer de rest van het project en installeer het project zelf
COPY . .
RUN uv sync --frozen --no-dev

# Start de applicatie vanuit de virtual environment via uv
CMD ["uv", "run", "--no-sync", "--no-dev", "python", "src/rekenspel/main.py"]