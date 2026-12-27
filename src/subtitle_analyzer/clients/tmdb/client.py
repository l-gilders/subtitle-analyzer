
import requests

from .models import TVSeries, ExternalIDs

BASE_URL = "https://api.themoviedb.org/3"
API_RAT = "eyJhbGciOiJIUzI1NiJ9.eyJhdWQiOiJkYmM3ZjRjMmNkZTg5OWUxYjJlYTdhNGNiYTg2NDcxMyIsIm5iZiI6MTc5MDg5MDI3MS4wNjMsInN1YiI6IjZhYmVkMTFmOTE1OWU2Yjc3NzNiYjEyZiIsInNjb3BlcyI6WyJhcGlfcmVhZCJdLCJ2ZXJzaW9uIjoxfQ.ulTynZH1D4JyYvZtk6LFoLGW88pBU8sip_L7MaFJL4w"

BASE_HEADERS = {
    "Authorization" : f"Bearer {API_RAT}",
    "accept" : "application/json"
}

def search_series(query: str) -> list[TVSeries]:
    URL = BASE_URL + "/search/tv"
    
    params = {
        "query": query,
    }
    
    response = requests.get(URL, params, headers=BASE_HEADERS)
    
    if response.status_code != 200:
        print(f"GET {URL} returned {response.status_code}: {response.reason}")
        return None
    
    series = []

    for res in response.json()["results"]:
        series.append(TVSeries.from_dict(res))

    return series

def get_ids_series(series_id: int) -> ExternalIDs:
    URL = BASE_URL + f"/tv/{series_id}/external_ids"

    response = requests.get(URL, headers=BASE_HEADERS)

    if response.status_code != 200:
        print(f"GET {URL} returned {response.status_code}: {response.reason}")
        return None

    return ExternalIDs.from_dict(response.json())