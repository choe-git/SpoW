import os
import requests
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
CLIENT_SECRET = os.getenv("SPOTIFY_CLIENT_SECRET")
WEATHER_API_KEY = os.getenv("WEATHER_API_KEY")
auth_manager = SpotifyClientCredentials(client_id=CLIENT_ID, client_secret=CLIENT_SECRET)
sp = spotipy.Spotify(auth_manager=auth_manager)

@app.get("/recommend")
def recommend(lat: float, lon: float, time:str):
    weather_url = f"https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={WEATHER_API_KEY}&units=metric"
    weather_res = requests.get(weather_url).json()
    if "weather" in weather_res:
        current_weather = weather_res["weather"][0]["main"]
    """
    날씨에 따른 음악 추천 알고리즘, 추가적인 개선이 필요할 부분
    """
    if current_weather == "Rain":
        genre = "jazz"
    elif current_weather == "Clear":
        genre = "pop"
    elif current_weather == "Clouds":
        genre = "chill"
    else:
        genre = "classic"
    results = sp.search(q=f"genre:{genre}", type='track', limit=6)
    tracks = []
    for track in results['tracks']['items']:
        tracks.append({
            "name": track['name'],
            "artist": track['artists'][0]['name'],
            "album_image": track['album']['images'][0]['url'],
            "link": track['external_urls']['spotify']
        })
    return {
        "weather": current_weather,
        "tracks": tracks
    }