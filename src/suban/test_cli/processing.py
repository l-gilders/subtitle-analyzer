
from typer import Typer

from suban.storage.local import LocalStorage
from suban.processing import Processor

app = Typer()

@app.command()
def process(id: int = 2488971):
    s = LocalStorage()
    p = Processor()

    with s.read_file(id) as handle:
        p.process_srt(handle)