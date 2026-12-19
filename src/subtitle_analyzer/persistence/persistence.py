
from abc import ABC, abstractmethod
from dataclasses import dataclass
from enum import Enum
from typing import Iterator

from .models import SubtitleMetaData

class ResultType(Enum):
    Success = 0,
    Error = 1

@dataclass
class Result:
    type: ResultType
    message: str

class Persistence(ABC):
    @abstractmethod
    def persist_subtitles(stream: Iterator[bytes], subtitle_meta: SubtitleMetaData) -> Result:
        """Persist an .srt through a datastream."""

    @abstractmethod
    def exists(subtitle_meta: SubtitleMetaData):
        """Check whether an .srt already exists."""