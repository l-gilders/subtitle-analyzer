
import os
import requests
import httpx

from .models import *
from suban.domain.helpers import URL

URL_BASE = URL('https://api.opensubtitles.com/api/v1')
API_KEY = 'e9fR6KhQDm4PJhE4AvLjEKWZysckR60K'

BASE_HEADERS = {
    "accept" : "application/json",
    "User-Agent" : "subtitle-analyzer v0.1",
    "API-Key" : API_KEY,
}

def download(body: DownloadBody) -> DownloadResponse:
    URL_DOWNLOAD = URL_BASE / "download"

    response = httpx.post(
        url=URL_DOWNLOAD.resolve(),
        json=body.model_dump(),
        headers=BASE_HEADERS
    )
    response.raise_for_status()
    
    return DownloadResponse.model_validate(response.json())
    
def search(query: SearchQuery) -> SearchResponse:
    URL_SEARCH = URL_BASE / "subtitles"

    response = httpx.get(
        url=URL_SEARCH.resolve(),
        params=query.model_dump(exclude_none=True),
        headers=BASE_HEADERS
    )
    response.raise_for_status() 

    return SearchResponse.model_validate(response.json())