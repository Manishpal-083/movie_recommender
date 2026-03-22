import requests
import pandas as pd
import time
from dotenv import load_dotenv
import os

load_dotenv()
API_KEY = os.getenv("TMDB_API_KEY")

BASE = "https://api.themoviedb.org/3"

def get_keywords(movie_id):
    url = f"{BASE}/movie/{movie_id}/keywords?api_key={API_KEY}"
    r = requests.get(url)
    if r.status_code != 200:
        return []
    data = r.json()
    return [k["name"] for k in data.get("keywords", [])]

def fetch_movies(pages=10):

    movies = []

    for page in range(1, pages + 1):
        print(f"Fetching page {page}")
        url = f"{BASE}/movie/popular?api_key={API_KEY}&page={page}"
        r = requests.get(url)
        if r.status_code != 200:
            continue

        data = r.json()

        for m in data["results"]:

            keywords = get_keywords(m["id"])

            movies.append({
                "title": m["title"],
                "overview": m["overview"],
                "genres": m["genre_ids"],
                "keywords": keywords,
                "rating": m["vote_average"],
                "popularity": m["popularity"]
            })

            time.sleep(0.1)

    df = pd.DataFrame(movies)
    df.to_csv("movies.csv", index=False)

    return df