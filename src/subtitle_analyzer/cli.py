
import typer

from pprint import pprint
from typer import Argument
from typing_extensions import Annotated

from subtitle_analyzer.clients.opensubtitles import opensubtitles
from subtitle_analyzer.clients.tmdb import tmdb;
from subtitle_analyzer.clients.tmdb.models import ExternalIDs;

app = typer.Typer()

@app.command()
def search_series(query: str):
    results = tmdb.search_series(query)
    pprint(results)

@app.command()
def try_base():
    base = IDs.from_dict({
        "tmdb_id": 1000
    })
    pprint(base)

@app.command()
def get_ids_series(id: int):
    ids = tmdb.get_ids_series(series_id=id)
    pprint(ids)

@app.command()
def download_subtitles(parent_id: str, season: int, episode: int):
    file_info = opensubtitles.get_file(imdb_id=parent_id, season=season, episode=episode)

    print("File: ")
    pprint(file_info)

    opensubtitles.download_subtitles(file_info)

if __name__ == "__main__":
    app()
