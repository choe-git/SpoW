import React, { useEffect, useState } from 'react';
import axios from 'axios';

function App() {
  const [musicData, setMusicData] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    navigator.geolocation.getCurrentPosition(
      async (position) => {
        const latitude = position.coords.latitude;
        const longitude = position.coords.longitude;
        const now = new Date().toLocaleString();
        try{
          const response = await axios.get('http://127.0.0.1:8000/recommend', {
            params: { lat: latitude, lon: longitude, time: now}
          });
          setMusicData(response.data);
          setLoading(false);
        } catch (error) {
          console.error("데이터 로드 실패", error);
          setLoading(false);
        }
      });
  }, []);

  if (loading) return <div style={styles.center}>로딩 중...</div>;
return (
    <div style={styles.container}>
      <header style={styles.header}>
        <h1>SpoW Music</h1>
        {musicData && (
          <div style={styles.weatherInfo}>
            <span style={styles.weatherBadge}>
              현재 날씨: {musicData.weather}
            </span>
          </div>
        )}
        <p>현재 위치 기반 추천 리스트</p>
      </header>

      <div style={styles.grid}>
        {musicData?.tracks.map((track, index) => (
          <div key={index} style={styles.card}>
            <img src={track.album_image} alt={track.name} style={styles.albumArt} />
            <div style={styles.info}>
              <h3 style={styles.title}>{track.name}</h3>
              <p style={styles.artist}>{track.artist}</p>
              <a href={track.link} target="_blank" rel="noreferrer" style={styles.button}>
                Spotify에서 듣기
              </a>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}

const styles = {
  container: { padding: '20px', backgroundColor: '#121212', color: 'white', minHeight: '100vh' },
  header: { textAlign: 'center', marginBottom: '40px' },
  grid: { display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(200px, 1fr))', gap: '20px' },
  card: { backgroundColor: '#181818', borderRadius: '8px', padding: '15px', textAlign: 'center' },
  albumArt: { width: '100%', borderRadius: '4px', marginBottom: '10px' },
  title: { fontSize: '1rem', margin: '10px 0 5px' },
  artist: { color: '#b3b3b3', fontSize: '0.8rem', marginBottom: '15px' },
  button: { display: 'inline-block', padding: '8px 16px', backgroundColor: '#1DB954', color: 'white', borderRadius: '20px', textDecoration: 'none', fontSize: '0.8rem' },
  center: { display: 'flex', justifyContent: 'center', alignItems: 'center', height: '100vh', backgroundColor: '#121212', color: 'white' }
};

export default App;