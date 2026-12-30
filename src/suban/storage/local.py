
import json
import os

from contextlib import contextmanager
from typing import Iterator, Annotated, Generator, IO
from pathlib import Path
from pydantic import TypeAdapter, Field

from .base import Storage, Result, ResultType, Gen

from suban.domain.models import FileInfo, MediaInfo, MovieInfo, EpisodeInfo
from suban.domain.types import MediaType

MediaItem = Annotated[MovieInfo | EpisodeInfo, Field(discriminator='type')]
_IndexAdapter = TypeAdapter(dict[int, FileInfo[MediaItem]])

class LocalStorage(Storage):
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

        index_bytes = self.INDEX_PATH.read_bytes()
        self._files = _IndexAdapter.validate_json(index_bytes)
    
    def __del__(self):
        with open(self.INDEX_PATH, "wb") as f:
            f.write(_IndexAdapter.dump_json(self._files))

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
        self._files[str(file_info.file_id)] = file_info.model_dump()

    def get_index(self):
        return self._files

    def get_file_by_id(self, file_id: int) -> FileInfo | None:
        if file_id in self._files:
            return self._files[file_id]

    def get_file_by_media(self, media_info: MediaInfo) -> FileInfo | None:
        if type(media_info) == MovieInfo:
            return self.__get_file_movie(media_info.imdb_id)
        if type(media_info) == EpisodeInfo:
            return self.__get_file_episode(media_info.parent_imdb_id, media_info.season, media_info.episode)

        return None

    def __get_file_movie(self, movie_info: MovieInfo) -> FileInfo | None:
        for v in self._files.values():
            info = FileInfo.model_validate(v)

            if info.media_info.imdb_id == movie_info.imdb_id and \
               info.type == MediaType.Movie:
                return info

        return None
    
    def __get_file_episode(self, episode_info: EpisodeInfo) -> FileInfo | None:
        for v in self._files.values():
            info = FileInfo.model_validate(v)

            if info.media_info.parent_imdb_id == episode_info.parent_imdb_id and \
               info.media_info.season == episode_info.season and \
               info.media_info.episode == episode_info.episode and \
               info.type == MediaType.Episode:
                return info

        return None

    def exists(self, file_id: int):
        indexed = file_id in self._files.keys

    @contextmanager
    def read_file(self, file_id: int) -> Gen[IO[str]]:
        if file_id not in self._files:
            raise ValueError('File ID not indexed')

        path = self.SUBTITLES_PATH / f"{file_id}.srt"

        with open(path, encoding='utf-8') as handle:
            yield handle