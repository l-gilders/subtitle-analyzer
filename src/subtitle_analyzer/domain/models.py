
from pydantic import BaseModel, ConfigDict

from .types import *

class BaseDTO(BaseModel):
    model_config = ConfigDict(extra="ignore", 
                              populate_by_name=True, 
                              serialize_by_alias=True, 
                              validate_by_alias=True)

class MediaInfo(BaseDTO):
    type: MediaType

    imdb_id: int            | None = None
    parent_imdb_id: int     | None = None
    season: int             | None = None
    episode: int            | None = None

class FileInfo(BaseDTO):
    file_id: int
    media_info: MediaInfo