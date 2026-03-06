import spotipy
import random
from spotipy.oauth2 import SpotifyOAuth

client_id = ""
client_secret = ""

redirect_uri = "http://127.0.0.1:8888/callback"
auth_manager = SpotifyOAuth(client_id=client_id, 
                            client_secret=client_secret,
                            redirect_uri=redirect_uri,
                            scope="playlist-read-private")
sp = spotipy.Spotify(auth_manager=auth_manager)
"""
def get_recommendation_by_keyword(weather, time_of_day):
    query = f"{weather} {time_of_day} genre:pop"
    results = sp.search(q=query, limit=5, type='track', market='KR')

    tracks = []
    for item in results['tracks']['items']:
        tracks.append({
            'name': item['name'],
            'artist': item['artists'][0]['name'],
            'album': item['album']['name'],
            'external_url': item['external_urls']['spotify']
        })
    return tracks 
실제 제목의 단어를 기준으로 가져오기. 매우 strict함
"""
"""
def get_recommendation_by_keyword(weather, time_of_day):
    query = f"{weather} {time_of_day} 감성"
    results = sp.search(q=query, limit=10, type='playlist', market='KR')
    search_items = results['playlists']['items']
    
    if not search_items:
        print("검색된 플레이리스트가 없습니다.")
        return []
        
    detailed_playlists = []
    for item in search_items:
        if not item: 
            continue

        if item.get('owner', {}).get('id') == 'spotify':
            continue
        try:
            p_info = sp.playlist(item['id'], fields="id,name,followers")
            detailed_playlists.append({
                'id': p_info['id'],
                'name': p_info['name'],
                'followers': p_info['followers']['total']
            })
        except:
            continue

    detailed_playlists.sort(key=lambda x: x['followers'], reverse=True)
    
    if not detailed_playlists:
        return []

    selected_playlists = []

    top_playlist = detailed_playlists.pop(0) 
    selected_playlists.append(top_playlist)

    candidates = [p for p in detailed_playlists if p['followers'] >= 20]
    
    num_to_select = min(4, len(candidates))
    selected_playlists.extend(random.sample(candidates, num_to_select))

    final_tracks = []
    for p in selected_playlists:
        try:
            p_tracks = sp.playlist_tracks(p['id'], limit=10)
            valid_tracks = [item['track'] for item in p_tracks['items'] if item.get('track') and item['track'].get('id')]
            
            if valid_tracks:
                random_track = random.choice(valid_tracks)
                final_tracks.append({
                    'playlist_name': p['name'],
                    'playlist_followers': p['followers'],
                    'name': random_track['name'],
                    'artist': random_track['artists'][0]['name'],
                    'popularity': random_track.get('popularity', 0),
                    'external_url': random_track['external_urls']['spotify']
                })
        except spotipy.exceptions.SpotifyException as e:
            continue
            
    return final_tracks
본인 외부의 플레이리스트에 대한 접속은 모두 차단된것이였음ㅠ
    
recommended_list = get_recommendation_by_keyword("Rainy", "Night")
for track in recommended_list:
    print(f"{track['name']} - {track['artist']}")
"""
