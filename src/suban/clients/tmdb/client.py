
import requests

from typing import Any, TypeVar
from pathlib import Path

from .models import *

from suban.domain.helpers import URL

BASE_URL = URL("https://api.themoviedb.org/3")
API_RAT = "eyJhbGciOiJIUzI1NiJ9.eyJhdWQiOiJkYmM3ZjRjMmNkZTg5OWUxYjJlYTdhNGNiYTg2NDcxMyIsIm5iZiI6MTc5MDg5MDI3MS4wNjMsInN1YiI6IjZhYmVkMTFmOTE1OWU2Yjc3NzNiYjEyZiIsInNjb3BlcyI6WyJhcGlfcmVhZCJdLCJ2ZXJzaW9uIjoxfQ.ulTynZH1D4JyYvZtk6LFoLGW88pBU8sip_L7MaFJL4w"

BASE_HEADERS = {
    "Authorization" : f"Bearer {API_RAT}",
    "accept" : "application/json"
}

def __call_client[Q: QueryBase, B: BodyBase, R: ResponseBase](
    url: URL,
    response_model: type[R],
    query: Q    | None = None,
    body: B     | None = None,
    additional_headers: dict[str, Any] | None = None
) -> R:
    headers = BASE_HEADERS

    if additional_headers is not None:
        headers |= additional_headers

    params = query.model_dump(exclude_none=True) if query is not None else None
    payload = body.model_dump(exclude_none=True) if body is not None  else None

    response = requests.get(
        url=url.resolve(), 
        params=params, 
        json=payload, 
        headers=headers
    )
    
    response.raise_for_status()
    return response_model.model_validate(response.json())

# ============================
#           Search
# ============================

SEARCH_URL = BASE_URL / "search"

def search_tv(query: SearchQueryTV) -> SearchResponseTV:
    return __call_client(
        SEARCH_URL / "tv",
        response_model=SearchResponseTV,
        query=query
    )
    

def search_movie(query: SearchQueryMovie) -> SearchQueryMovie:
    return __call_client(
        SEARCH_URL / "movie",
        response_model=SearchResponseMovie,
        query=query
    )

# ============================
#            IDs
# ============================

def external_ids_movie(movie_id: int) -> ExternalIDsResponseMovie:
    return __call_client(
        BASE_URL / "movie" / movie_id / "external_ids",
        response_model=ExternalIDsResponseMovie
    )

def external_ids_series(series_id: int) -> ExternalIDsResponseMovie:
    return __call_client(
        BASE_URL / "tv" / series_id / "external_ids",
        response_model=ExternalIDsResponseMovie
    )
