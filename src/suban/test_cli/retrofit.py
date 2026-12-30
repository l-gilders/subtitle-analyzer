
import os
import json

from typer import Typer

from suban.clients.tmdb import client as TmdbClient
from suban.clients.opensubtitles import client as OpenSubClient
from suban.storage.local import LocalStorage

from suban.clients.opensubtitles.models import SearchQuery
from suban.domain.models import FileInfo, MediaInfo
from suban.domain.types import ImdbID, MediaType

class RetroFit:
    def retrofit(self):
        self.p = LocalStorage()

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
    p = LocalStorage()

    files = os.listdir(p.SUBTITLES_PATH)
    files = list([ int(f.removesuffix('.srt')) for f in files if f != 'index.json' ])

    with open(p.INDEX_PATH) as i:
        index = [ int(k) for k in dict(json.load(i)).keys()]

    files.sort()
    index.sort()

    print(files)
    print(index)
    print(files == index)

@app.command()
def add_types():
    from suban.domain.models import FileInfo, MovieInfo, MediaInfo, EpisodeInfo
    from pprint import pprint
    from pathlib import Path

    path = Path("/home/louis/projects/subtitle-analyzer/subtitles/index.json")
                
    with open(path) as f:
        indices = dict(json.load(f))

    pprint(indices, indent=3)

    for index in indices.values():
        if index['media_info']['imdb_id'] is None:
            index['media_info']['type'] = 'tv'
            index['media_info'] = EpisodeInfo.model_validate(index['media_info']).model_dump()
        else:
            index['media_info']['type'] = 'movie'
            index['media_info'] = MovieInfo.model_validate(index['media_info']).model_dump()

    print('-----------------------------------------------')
    pprint(indices, indent=3)

    with open(path, 'w') as f:
        json.dump(indices, f, indent=3)

if __name__ == '__main__':
    app()