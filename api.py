import gzip
import os
import pickle
from pathlib import Path

import pandas as pd
from fastapi import FastAPI, HTTPException, Query

MODEL_DIR = Path(os.getenv("MODEL_DIR", Path(__file__).parent))

with open(MODEL_DIR / "movie_dict.pkl", "rb") as file:
    movies = pd.DataFrame(pickle.load(file)).reset_index(drop=True)

with gzip.open(MODEL_DIR / "similarity_compressed.pkl.gz", "rb") as file:
    similarity = pickle.load(file)

titles = movies["title"].astype(str)

app = FastAPI(title="Movie Recommender API")


@app.get("/health")
def health():
    return {"status": "ok", "movies": len(movies)}


@app.get("/movies")
def search(q: str = "", limit: int = Query(20, ge=1, le=100)):
    found = titles[titles.str.contains(q, case=False, regex=False)]
    return {"titles": found.head(limit).tolist()}


@app.get("/recommend")
def recommend(title: str, count: int = Query(5, ge=1, le=20)):
    matches = titles.index[titles.str.lower() == title.strip().lower()]
    if len(matches) == 0:
        raise HTTPException(404, "Movie not found. Use /movies?q=word to find the exact title.")
    index = int(matches[0])
    scores = similarity[index]
    order = sorted(range(len(scores)), key=lambda k: scores[k], reverse=True)
    picks = [k for k in order if k != index][:count]
    return {"movie": titles[index], "recommendations": [titles[k] for k in picks]}