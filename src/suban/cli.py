
from typer import Typer, Option
from typing import Annotated

from suban.clients.opensubtitles import client as OpenSubClient, models as OpenSubModels

app = Typer()

@app.command()
def download_movie(
    imdb_id: Annotated[str, Option(help="Imdb ID of the movie")]
):
    pass

@app.command()
def download_episode(
    parent_imdb_id: Annotated[str, Option(help="Imdb ID of the show")],
    season: Annotated[int, Option(help="Season number")],
    episode: Annotated[int, Option(help="Season number")],
):
    pass

if __name__ == '__main__':
    app()