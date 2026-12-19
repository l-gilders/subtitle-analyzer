
from dataclasses import dataclass, field

from ..shared.models import Base

@dataclass
class ExternalIDs(Base):
    id: int 
    imdb_id: str | None = None

@dataclass
class TVSeries(Base):
    backdrop_path: str
    original_language: str
    original_name: str
    overview: str
    poster_path: str
    first_air_date: str
    name: str
    genre_ids: list[int] | None = None
    origin_country: list[str] | None = None
    adult: bool | None = True
    id: int | None = None
    popularity: float | None = None
    vote_average: float | None = None
    vote_count: int | None = None