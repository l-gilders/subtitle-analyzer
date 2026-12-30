
from typer import Typer
from pprint import pprint

from suban.clients.tmdb import client as tmdb
from suban.clients.tmdb.models import SearchQueryMovie, SearchQueryTV

app = Typer()

@app.command()
def search_movie(query: str):
    response = tmdb.search_movie(
        SearchQueryMovie(query=query)
    )

    pprint(response.model_dump(), indent=4)


@app.command()
def search_tv(query: str):
    response = tmdb.search_tv(
        SearchQueryTV(query=query)
    )

    pprint(response.model_dump(), indent=4)