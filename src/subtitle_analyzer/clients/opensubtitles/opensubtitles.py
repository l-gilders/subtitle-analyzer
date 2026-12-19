
import os
import requests

from .models import FileInfo

BASE_URL = 'https://api.opensubtitles.com/api/v1'
API_KEY = 'e9fR6KhQDm4PJhE4AvLjEKWZysckR60K'

BASE_HEADERS = {
    "accept" : "application/json",
    "User-Agent" : "subtitle-analyzer v0.1",
    "API-Key" : API_KEY,
}

SUBTITLE_FOLDER = './subtitles'

def download_subtitles(file_info: FileInfo):
    URL = BASE_URL + "/download"
    
    if not os.path.exists(SUBTITLE_FOLDER):
        os.makedirs(SUBTITLE_FOLDER)

    file_path = os.path.join(SUBTITLE_FOLDER, str(file_info.file_id))

    params = {
        "file_id" : file_info.file_id,
    }

    response = requests.post(
        url=URL,
        headers=BASE_HEADERS,
        params=params
    )

    if not response.ok:
        print("API call failed: status code {}\n{}".format(response.status_code, response.text))
        return
    
    link = response.json()['link']
    print(link)

    response = requests.get(link, stream=True)

    if response.ok:
        print("saving to", os.path.abspath(file_path))

        with open(file_path, 'wb') as f:
            for chunk in response.iter_content(chunk_size=1024 * 8):
                if chunk:
                    f.write(chunk)
                    f.flush()
                    os.fsync(f.fileno())
    else:  # HTTP status code 4XX/5XX
        print("Download failed: status code {}\n{}".format(response.status_code, response.text))

def get_file(imdb_id: str, season: int, episode: int) -> FileInfo:
    URL = BASE_URL + "/subtitles"

    params = {
        "parent_imdb_id" : imdb_id,
        "season_number" : season,
        "episode_number" : episode,
        "type" : "episode",
        "languages" : "es",
    }
    
    response = requests.get(
        url=URL,
        params=params,
        headers=BASE_HEADERS
    )

    if not response.ok:
        print("API call failed: status code {}\n{}".format(response.status_code, response.text))
        return None
    
    optimum = find_optimum(response.json()['data'])
    file = optimum['attributes']['files'][0]
    
    return FileInfo.from_dict(file)

def find_optimum(subtitles: list):
    if len(subtitles) == 0:
        return None

    max = subtitles[0]

    for current in subtitles: 
        if current['attributes']['download_count'] > max['attributes']['download_count']:
            max = current

    return max