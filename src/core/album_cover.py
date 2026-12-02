from ytmusicapi import YTMusic

yt = YTMusic()

def get_album_cover(artista, album):
    resultados = yt.search(f"{artista} {album}", filter="albums", limit=1)
    
    if not resultados:
        resultados = yt.search(f"{artista} {album}", filter="videos", limit=1)
        
    if resultados and resultados[0].get("thumbnails"):
        url = resultados[0]["thumbnails"][-1]["url"]
        return url.split("=")[0] + "=w1000-h1000-l90-rj"
        
    return None