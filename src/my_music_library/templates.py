"""Set up jinja templates package path."""

from fastapi.templating import Jinja2Templates
from jinja2 import Environment, PackageLoader, select_autoescape

templates = Jinja2Templates(
    env=Environment(
        loader=PackageLoader(package_name="my_music_library", package_path="templates"),
        autoescape=select_autoescape(),
    )
)
