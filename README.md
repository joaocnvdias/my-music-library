# my-music-library

A web application to track a personal vinyl and CD collection.

## Dev Setup

Install the pre-commit hooks once after cloning:

```bash
uv run pre-commit install
```

### Run the app

First start the Postgres database.

```bash
docker compose up -d db # detached
```

Then run the app.

```bash
uv run uvicorn --factory my_music_library.app:create_app --host localhost --port 8000

```

```bash
# first run / change to dockerfile
docker compose up --build
docker compose up
docker compose down #stop
```
