
from typing import Iterator

from ..persistence import Persistence, Result
from ..models import SubtitleMetaData

class LocalPersistence(Persistence):
    def persist_subtitles(stream: Iterator[bytes], subtitle_meta: SubtitleMetaData) -> Result:
        

        for chunk in stream:
            if chunk:
                f.write(chunk)
                f.flush()
                os.fsync(f.fileno())


    def exists(subtitle_meta: SubtitleMetaData):
        """Check whether a .srt already exists."""

    def __init__():
        pass