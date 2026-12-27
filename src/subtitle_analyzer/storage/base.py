
from abc import ABC, abstractmethod
from dataclasses import dataclass
from enum import Enum
from typing import Iterator

from subtitle_analyzer.domain.models import FileInfo, MediaInfo

class ResultType(Enum):
    Success = 0,
    Error = 1

@dataclass
class Result:
    type: ResultType
    message: str | None = None

class Persistence(ABC):
    @abstractmethod
    def __init__(self):
        """Initializer"""
            
    @abstractmethod
    def persist_subtitles(stream: Iterator[bytes], subtitle_meta: FileInfo) -> Result:
        """Persist an .srt through a datastream."""

    @abstractmethod
    def index_file(self, file_info: FileInfo):
        """Write file information into index."""

    def get_file_id(self, file_id: int) -> FileInfo | None:
        """Get file info by file id. Return None if non existent."""
        
    def get_file_movie(self, imdb_id: int) -> FileInfo | None:
        """Get movie file info by imdb id. Return None if non existent."""
    
    def get_file_tv(self, parent_imdb_id: int, season: int, episode: int) -> FileInfo | None:
        """Get episode file info by parent imdb id, season and episode. Return None if non existent."""
    
