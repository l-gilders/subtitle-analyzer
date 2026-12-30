
from typing import Generic, Annotated, TypeVar
from pydantic import Field

from suban.domain.models import BaseDTO
from .types import Year, Page, Score, NonNegativeInt

# ============================
#           Base
# ============================

class QueryBase(BaseDTO): ...
class BodyBase(BaseDTO): ...
class ResponseBase(BaseDTO): ...

# ============================
#           Search
# ============================

# --------- Request ------------

class SearchQueryBase(QueryBase):
    query: str
    include_adult: bool | None = None
    language: str       | None = None
    page: Page          | None = None
    year: Year          | None = None

class SearchQueryTV(SearchQueryBase):
    first_air_date_year: Year   | None = None 

class SearchQueryMovie(SearchQueryBase):
    primary_release_year: Year  | None = None
    region: str                 | None = None

# --------- Response ------------

class SearchResultBase(BaseDTO):
    id: int
    overview: str               | None = None
    poster_path: str            | None = None
    backdrop_path: str          | None = None
    genre_ids: list[int] = Field(default_factory=list)
    popularity: Score           | None = None
    vote_average: Score         | None = None   
    vote_count: NonNegativeInt  | None = None
    original_language: str      | None = None
    adult: bool                 | None = None

class MovieSearchResult(SearchResultBase):
    title: str
    original_title: str
    release_date: str   | None = None
    video: bool         | None = None

class TVSearchResult(SearchResultBase):
    name: str
    original_name: str
    origin_country: list[str] = Field(default_factory=list)
    first_air_date: str | None = None

TSearchResult = TypeVar('TResult', bound=SearchResultBase)
class SearchResponseBase(BaseDTO, Generic[TSearchResult]):
    page: Page
    results: list[TSearchResult]
    total_pages: NonNegativeInt
    total_results: NonNegativeInt

class SearchResponseTV(SearchResponseBase): ...
class SearchResponseMovie(SearchResponseBase): ...

# ============================
#        External IDs
# ============================

class ExternalIDsQueryBase(QueryBase): ...

class ExternalIDsQueryMovie(ExternalIDsQueryBase):
    movie_id: int

class ExternalIDsQueryTV(ExternalIDsQueryBase):
    series_id: int

class ExternalIDsResponseBase(BaseDTO):
    tmdb_id: Annotated[int, Field(alias='id')]
    imdb_id: str | None = None

class ExternalIDsResponseTV(ExternalIDsResponseBase): ...
class ExternalIDsResponseMovie(ExternalIDsResponseBase): ...