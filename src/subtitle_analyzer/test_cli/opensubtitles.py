
import typer

from pprint import pprint

from subtitle_analyzer.providers.opensubtitles import client
from subtitle_analyzer.providers.opensubtitles.models import *

app = typer.Typer()

@app.command()
def search(parent_imdb_id: str, 
           season_number: int,
           episode_number: int):
    query = SearchQuery(
        parent_imdb_id=parent_imdb_id,
        episode_number=episode_number,
        season_number=season_number,
    )

    pprint(client.search(query).model_dump())

@app.command()
def download(file_id: int):
    body = DownloadBody(file_id=file_id)

    pprint(client.download(body).model_dump())

@app.command()
def test():
    import json
    import os

    from pathlib import Path

    path = Path("./test.json")

    with open(path, "r") as f:
        d = dict(json.load(f))

    from pydantic import BaseModel

    class Info(BaseModel):
        x: int
        y: str
        z: str
    
    info = Info(
        x = 1,
        y = "hello",
        z = "world"
    )

    with open(path, "w") as f:
        json.dump(d, f, indent=2)

if __name__ == '__main__':
    app()