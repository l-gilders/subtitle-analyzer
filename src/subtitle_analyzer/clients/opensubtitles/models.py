
from enum import StrEnum
from dataclasses import dataclass
from typing import Annotated

from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field, PlainSerializer

from subtitle_analyzer.domain.models import BaseDTO
from subtitle_analyzer.domain.types import ImdbID, MediaType

# ==========================
#          Files
# ==========================

class FileInfo(BaseDTO):
    file_id: int    | None = None
    cd_number: int  | None = None
    file_name: str  | None = None

# ==========================
#          Search
# ==========================
    
class SearchQuery(BaseDTO):
    episode_number: int     | None = None
    open_id: int            | None = Field(alias="id", default=None)
    imdb_id: ImdbID         | None = None
    languages: str          | None = None
    parent_imdb_id: ImdbID  | None = None
    parent_tmdb_id: int     | None = None
    season_number: int      | None = None
    tmdb_id: int            | None = None
    type: MediaType         | None = None

class SearchAttributes(BaseDTO):
    subtitle_id: str        | None = None
    language: str           | None = None
    download_count: int     | None = None
    hd: bool                | None = None
    fps: float              | None = None
    votes: int              | None = None
    ratings: float          | None = None
    from_trusted: bool      | None = None
    files: list[FileInfo]   | None = None

class SearchData(BaseDTO):
    id: str                         | None = None
    type: str                       | None = None
    attributes: SearchAttributes    | None = None

class SearchResponse(BaseDTO):
    total_count: int        | None = None
    data: list[SearchData]  | None = None
    
# ==========================
#        Download               
# ==========================

class DownloadBody(BaseDTO):
    file_id: int
    file_name: str  | None = None

class DownloadResponse(BaseDTO):
    link: str = Field(min_length=1)
    file_name: str = Field(min_length=1)
    requests: int
    remaining: int
    message: str = Field(min_length=1)
    reset_time: str = Field(min_length=1)
    reset_time_utc: datetime