import os
from fastapi import FastAPI
from dotenv import load_dotenv
from fastapi.middleware.cors import CORSMiddleware
import spotipy
from spotipy.oauth2 import SpotifyClientCredentials

load_dotenv()

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

CLIENT_ID = os.getenv("SPOTIFY_CLIENT_ID")
CLEINT_SECRET = os.getenv("SPOTIFY_CLIENT_SECRET")
auth_manager = SpotifyClientCredentials(client_id=CLIENT_ID, client_secret=CLEINT_SECRET)
sp = spotipy.Spotify(auth_manager=auth_manager)

@app.get("/")
def home():
    return {"message" : "SpoW Server"}

@app.get("/recommend")
def recommend(lat: float, lon: float, time:str):
    weather_query = "gerne:chill"
    results = sp.search(q=weather_query, type='track', limit=5)
    tracks = []
    for track in results['tracks']['items']:
        tracks.append({
            "name": track['name'],
            "artist": track['artists'][0]['name'],
            "album_image": track['album']['images'][0]['url'],
            "link": track['external_urls']['spotify']
        })
    return {
        "weather": "Cloudy",
        "tracks": tracks
    }