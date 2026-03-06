import spotipy
from spotipy.oauth2 import SpotifyClientCredentials
import pandas as pd

CLIENT_ID = ""
CLIENT_SECRET = ""

auth_manager = SpotifyClientCredentials(client_id=CLIENT_ID, client_secret=CLIENT_SECRET)
sp_public = spotipy.Spotify(auth_manager=auth_manager)

results = sp_public.search(q='artist:Frank Ocean', type='track', limit=5)
track_list = []
for i, track in enumerate(results['tracks']['items']):
    track_id = track['id']
    track_name = track['name']
    track_list.append(track_id)
    print(f"{i+1}. {track_name} (ID: {track_id})")

features = sp_public.audio_features(track_list)

df_features = pd.DataFrame(features)

ml_features = df_features[['id', 'danceability', 'energy', 'valence', 'tempo', 'acousticness']]
print(ml_features)

#어차피 spotify에서 feature를 못받는다는 결론