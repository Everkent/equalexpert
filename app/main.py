from fastapi import FastAPI
from app.service import get_gists

app = FastAPI()

@app.get("/{username}")
def fetch_gists(username: str):
    return get_gists(username)