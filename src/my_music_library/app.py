"""FastAPI app factory."""

from importlib.metadata import version

from fastapi import FastAPI, Request, Response

from my_music_library.templates import templates


def create_app() -> FastAPI:
    """App factory."""
    app = FastAPI(title="Audio Physical Media Library", version=version("my-music-library"))

    @app.get("/")
    def homepage(request: Request) -> Response:
        return templates.TemplateResponse(request, "homepage.html")

    return app
