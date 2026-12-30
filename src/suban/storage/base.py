
from abc import ABC, abstractmethod
from dataclasses import dataclass
from enum import Enum
from typing import Generator, Iterator, IO
from contextlib import contextmanager

from suban.domain.models import FileInfo, MediaInfo

class ResultType(Enum):
    Success = 0,
    Error = 1

@dataclass
class Result:
    type: ResultType
    message: str | None = None

type Gen[T] = Generator[T, None, None]

class Storage(ABC):
    @abstractmethod
    def __init__(self):
        """Initializer"""
            
    @abstractmethod
    def persist_subtitles(stream: Iterator[bytes], subtitle_meta: FileInfo) -> Result:
        """Persist an .srt through a datastream."""

    @abstractmethod
    def index_file(self, file_info: FileInfo):
        """Write file information into index."""
    
    @abstractmethod
    def get_file_by_id(self, file_id: int) -> FileInfo | None:
        """Get file info by file id. Return None if non existent."""

    @abstractmethod
    def get_file_by_media(self, media_info: MediaInfo) -> FileInfo | None:
        """Get movie file info by its media info. Return None if non existent."""

    @abstractmethod
    def read_file(self, file_id: int) -> Gen[IO[str]]:
        """Open a file."""
