import requests

def api_search(keyword: str):
    url = "https://anidb.net/api/search"
    params = {"q": keyword}
    r = requests.get(url, params=params)
    return r.json()
