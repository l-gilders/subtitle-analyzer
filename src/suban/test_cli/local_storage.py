
import shutil

from pathlib import Path
from typer import Typer
from pprint import pprint

from suban.storage.local import LocalStorage
from suban.domain.models import FileInfo, MediaInfo
from suban.domain.types import MediaType

STORAGE_PATH = Path("/home/louis/projects/subtitle-analyzer/src/subtitle_analyzer/test_cli/storage")

app = Typer()

class LocalStorageTest:
    def __init__(self):
        self.persistence = LocalStorage(path=STORAGE_PATH)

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

@app.command()
def adapter_sanity():
    from suban.storage.local import _IndexAdapter

    payload_python = {
        "10": {
            "file_id": 10,
            "media_info": {"type": "movie", "imdb_id": 12345},
        },
        "20": {
            "file_id": 20,
            "media_info": {"type": "tv", "parent_imdb_id": 999, "season": 1, "episode": 2},
        },
    }

    result = _IndexAdapter.validate_python(payload_python)
    pprint(_IndexAdapter.dump_python(result))

    payload_json = """{
        "10": {
            "file_id": 10,
            "media_info": {"type": "movie", "imdb_id": 12345}
        },
        "20": {
            "file_id": 20,
            "media_info": {"type": "tv", "parent_imdb_id": 999, "season": 1, "episode": 2}
        }
    }"""

    result = _IndexAdapter.validate_json(payload_json)
    pprint(_IndexAdapter.dump_python(result))

@app.command()
def read_file(id: int):
    p = LocalStorage()

    with p.read_file(id) as f:
        for i in f:
            print(i)
            print("-------------------------------")

if __name__ == '__main__':
    app()