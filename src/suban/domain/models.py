
from pydantic import BaseModel, ConfigDict
from typing import Literal

from .types import *

class BaseDTO(BaseModel):
    model_config = ConfigDict(extra="ignore", 
                              populate_by_name=True, 
                              serialize_by_alias=True, 
                              validate_by_alias=True,)

# ==========================
#      Files & Media
# ==========================

class MediaInfo(BaseDTO):
    """Base class for media types"""

class MovieInfo(MediaInfo):
    type: Literal['movie']

    imdb_id: int    | None = None

class EpisodeInfo(MediaInfo):
    type: Literal['tv']

    parent_imdb_id: int | None = None
    season: int         | None = None
    episode: int        | None = None

class FileInfo[TMediaInfo: MediaInfo](BaseDTO):
    file_id: int
    media_info: TMediaInfo
