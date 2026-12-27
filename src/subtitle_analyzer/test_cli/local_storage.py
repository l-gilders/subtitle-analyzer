
import shutil

from pathlib import Path
from typer import Typer
from pprint import pprint

from subtitle_analyzer.storage.local import LocalPersistence
from subtitle_analyzer.domain.models import FileInfo, MediaInfo
from subtitle_analyzer.domain.types import MediaType

STORAGE_PATH = Path("/home/louis/projects/subtitle-analyzer/src/subtitle_analyzer/test_cli/storage")

app = Typer()

class LocalStorageTest:
    def __init__(self):
        self.persistence = LocalPersistence(path=STORAGE_PATH)

    def __del__(self):
        del self.persistence
        shutil.rmtree(STORAGE_PATH)

@app.command()
def init_cleanup():
    p = LocalStorageTest()  

    assert STORAGE_PATH.exists()
    assert (STORAGE_PATH / 'index.json').exists()

    del p   

    assert not STORAGE_PATH.exists()
    assert not (STORAGE_PATH / 'index.json').exists()

@app.command()
def index():
    p = LocalStorageTest()

    f1 = FileInfo(
        file_id=str(1001),
        media_info=MediaInfo(type=MediaType.Movie)
    )
    f2 = FileInfo(
        file_id=str(1002),
        media_info=MediaInfo(type=MediaType.Movie)
    )
    f3 = FileInfo(
        file_id=str(1003),
        media_info=MediaInfo(type=MediaType.Movie)
    )

    p.persistence.index_file(file_info=f1)
    p.persistence.index_file(file_info=f2)

    pprint(p.persistence.get_file_id(file_id=f1.file_id))
    pprint(p.persistence.get_file_id(file_id=2000))

if __name__ == '__main__':
    app()