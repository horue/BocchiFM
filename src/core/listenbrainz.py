import time
import logging

import requests

from core.config import USERNAME
from core.album_cover import get_album_cover

LISTENBRAINZ_USER = USERNAME
API_BASE = "https://api.listenbrainz.org/1"


logging.basicConfig(filename='scrobbling_errors.log', level=logging.ERROR,
                    format='%(asctime)s - %(levelname)s - %(message)s')

session = requests.Session()
session.headers.update({"User-Agent": "BocchiFM/1.0"})

ultima_musica = None


def _extract(listen):
    metadata = listen.get("track_metadata") or {}
    additional = metadata.get("additional_info") or {}

    musica = metadata.get("track_name")
    artista = metadata.get("artist_name")
    album_name = metadata.get("release_name") or additional.get("release_name") or musica
    duration = additional.get("duration_ms")
    album_art = get_album_cover(artista, album_name)

    return musica, artista, album_art, album_name, duration


def get_music():
    global ultima_musica

    try:
        response = session.get(f"{API_BASE}/user/{LISTENBRAINZ_USER}/playing-now",
                               timeout=10)
        response.raise_for_status()
        data = response.json()
    except (requests.RequestException, ValueError) as e:
        logging.error(f"Falha ao obter música: {e}")
        return None, None, None, None, None

    listens = data.get("payload", {}).get("listens") or []
    if not listens:
        return None, None, None, None, None

    musica, artista, album_art, album_name, duration = _extract(listens[0])

    if musica != ultima_musica:
        print(f"Agora tocando: {musica} - {artista}")
        ultima_musica = musica

    return musica, artista, album_art, album_name, duration


def verify():
    while True:
        print(get_music())
        time.sleep(3)


if __name__ == "__main__":
    verify()
