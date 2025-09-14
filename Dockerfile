# syntax=docker/dockerfile:1.7
FROM python:3.12-slim AS base

# Copia o binário do uv para dentro da imagem (método recomendado nos docs)
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

# Otimizações recomendadas
ENV UV_COMPILE_BYTECODE=1 \
    UV_LINK_MODE=copy

WORKDIR /app

# 1) Cache de dependências: copie só manifestos e sincronize deps (sem instalar o projeto)
#    use BuildKit cache para acelerar rebuilds
COPY pyproject.toml uv.lock* ./
RUN --mount=type=cache,target=/root/.cache/uv \
    uv sync --locked --no-install-project --no-dev

# 2) Agora copie o código e sincronize o projeto (instalação não-editável para prod)
ADD . /app
RUN --mount=type=cache,target=/root/.cache/uv \
    uv sync --locked --no-dev --no-editable

# Opcional: expõe a venv no PATH (alternativa aos comandos com `uv run`)
ENV PATH="/app/.venv/bin:${PATH}"

# Comando de execução (ajuste se seu entrypoint for outro)
CMD ["uv", "run", "python", "app/main.py"]
# CMD ["uv", "run", "gunicorn", "-w", "4", "-k", "uvicorn.workers.UvicornWorker", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]