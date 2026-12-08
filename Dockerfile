FROM python:3.14-alpine
COPY --from=ghcr.io/astral-sh/uv:0.13.10 /uv /uvx /bin/
WORKDIR /app
COPY pyproject.toml uv.lock ./
COPY src ./src
RUN uv sync --locked --no-dev --no-editable
EXPOSE 8000
CMD [".venv/bin/uvicorn", "--factory", "my_music_library.app:create_app", "--host", "0.0.0.0", "--port", "8000"]
