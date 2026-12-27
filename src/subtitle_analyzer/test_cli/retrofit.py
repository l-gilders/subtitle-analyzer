
import os
import json

from typer import Typer

from subtitle_analyzer.clients.tmdb import client as TmdbClient
from subtitle_analyzer.clients.opensubtitles import client as OpenSubClient
from subtitle_analyzer.storage.local import LocalPersistence

from subtitle_analyzer.clients.opensubtitles.models import SearchQuery
from subtitle_analyzer.domain.models import FileInfo, MediaInfo
from subtitle_analyzer.domain.types import ImdbID, MediaType

class RetroFit:
    def retrofit(self):
        self.p = LocalPersistence()

        self.parent_imdb_id = 417299

        self.file_ids = set([ int(f.removesuffix('.srt'))
            for f 
            in os.listdir(self.p.SUBTITLES_PATH)
            if f != 'index.json'
        ])

        self.found = set()

        for self.season in [1, 2]:
            for self.episode in range(1, 11):
                query = SearchQuery(
                    parent_imdb_id=ImdbID(self.parent_imdb_id),
                    season_number=self.season,
                    episode_number=self.episode,
                    languages='es'
                )

                self.res = OpenSubClient.search(query)
                print(f"episode {self.episode}: {self.res.total_count}")

                self.evaluate()

            print(self.file_ids.difference(self.found))

    def evaluate(self):
        for d in self.res.data:
            for f in d.attributes.files:
                if f.file_id in self.file_ids:
                    self.found.add(f.file_id)
                    print(f'{f.file_id} covers {self.parent_imdb_id}, s{self.season}e{self.episode}')

                    info = FileInfo(
                        file_id=f.file_id,
                        media_info=MediaInfo(
                            type=MediaType.Episode,
                            parent_imdb_id=self.parent_imdb_id,
                            season=self.season,
                            episode=self.episode
                        )
                    )

                    self.p.index_file(info)

                    return
        print(f'No file found for {self.parent_imdb_id}, s{self.season}e{self.episode}')
      

app = Typer()

@app.command()
def retrofit():
    RetroFit().retrofit()

@app.command()
def verify():
    p = LocalPersistence()

    files = os.listdir(p.SUBTITLES_PATH)
    files = list([ int(f.removesuffix('.srt')) for f in files if f != 'index.json' ])

    with open(p.INDEX_PATH) as i:
        index = [ int(k) for k in dict(json.load(i)).keys()]

    files.sort()
    index.sort()

    print(files)
    print(index)
    print(files == index)

if __name__ == '__main__':
    app()