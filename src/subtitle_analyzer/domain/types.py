
from enum import StrEnum
from typing import Annotated

from pydantic import PlainSerializer

class MediaType(StrEnum):
    Movie   = "movie"
    Episode = "episode"

ImdbID = Annotated[
    str,
    PlainSerializer(lambda v: int(v.removeprefix("tt")), return_type=int),
]