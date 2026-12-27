
import json
import os

from typing import Iterator
from pathlib import Path

from .base import Persistence, Result, ResultType

from subtitle_analyzer.domain.models import FileInfo, MediaInfo
from subtitle_analyzer.domain.types import MediaType


class LocalPersistence(Persistence):
    def __init__(self, path: Path | None = None):
        if path == None:
            path = Path("/home/louis/projects/subtitle-analyzer/subtitles")

        self.SUBTITLES_PATH = path
        self.INDEX_PATH = self.SUBTITLES_PATH / "index.json"

        if not self.SUBTITLES_PATH.exists():
            self.SUBTITLES_PATH.mkdir(parents=True, exist_ok=True)

        if not self.INDEX_PATH.exists():
            with open(self.INDEX_PATH, "x") as f:
                f.write("{}")

        self.files = dict(json.load(open(self.INDEX_PATH, "r")))

    def __del__(self):
        file = open(self.INDEX_PATH, "w")
        json.dump(self.files, file, indent=3)
    
    def persist_subtitles(self, stream: Iterator[bytes], file_info: FileInfo) -> Result:
        file_path = self.SUBTITLES_PATH / file_info.file_id

        if file_path.exists():
            return Result(type=ResultType.Error, message="File with that ID already exists")

        with open(file_path, 'wb') as f:
            for chunk in stream:
                if chunk:
                    f.write(chunk)
                    f.flush()
                    os.fsync(f.fileno())

        self.index_file(file_info)

        return Result(type=ResultType.Success)

    def index_file(self, file_info: FileInfo):
        self.files[str(file_info.file_id)] = file_info.model_dump()

    def get_file_id(self, file_id: int) -> FileInfo | None:
        if file_id in self.files:
            return self.files[file_id]
        
        return 

    def get_file_movie(self, imdb_id: int) -> FileInfo | None:
        for v in self.files.values():
            info = FileInfo.model_validate(v)

            if info.media_info.imdb_id == imdb_id and \
               info.type == MediaType.Movie:
                return info

        return None
    
    def get_file_tv(self, parent_imdb_id: int, season: int, episode: int) -> FileInfo | None:
        for v in self.files.values():
            info = FileInfo.model_validate(v)

            if info.media_info.parent_imdb_id == parent_imdb_id and \
               info.media_info.season == season and \
               info.media_info.episode == episode and \
               info.type == MediaType.Episode:
                return info

        return None

    