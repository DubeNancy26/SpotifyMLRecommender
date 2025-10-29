// ============================================================
// FILE: src/App.jsx
// Main Application Component - Spotify Clone
// FIXED VERSION
// ============================================================

import React, { useState, useEffect } from 'react';
import Sidebar from './components/Sidebar';
import TopBar from './components/TopBar';
import MainContent from './components/MainContent';
import PlayerBar from './components/PlayerBar';

const API_BASE_URL = 'http://localhost:5000/api';

export default function App() {
  const [currentPage, setCurrentPage] = useState('home');
  const [searchQuery, setSearchQuery] = useState('');
  const [suggestions, setSuggestions] = useState([]);
  const [recommendations, setRecommendations] = useState([]);
  const [featured, setFeatured] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const [selectedSong, setSelectedSong] = useState(null);
  const [favorites, setFavorites] = useState([]);
  const [showSuggestions, setShowSuggestions] = useState(false);

  useEffect(() => {
    fetchFeaturedSongs();
  }, []);

  const fetchFeaturedSongs = async () => {
    try {
      const response = await fetch(`${API_BASE_URL}/featured-songs`);
      const data = await response.json();
      setFeatured(data.songs || []);
    } catch (err) {
      console.error('Error fetching featured songs:', err);
    }
  };

  const handleSearch = async (value) => {
    setSearchQuery(value);
    if (value.length < 2) {
      setSuggestions([]);
      return;
    }

    try {
      const response = await fetch(`${API_BASE_URL}/search?q=${encodeURIComponent(value)}`);
      const data = await response.json();
      setSuggestions(data.songs || []);
    } catch (err) {
      console.error('Error searching:', err);
    }
  };

  const handleSelectSong = async (song) => {
    setSelectedSong(song);
    setShowSuggestions(false);
    setLoading(true);
    setError('');

    try {
      const response = await fetch(`${API_BASE_URL}/recommend`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          song_name: song.track_name,
          artist_name: song.artist_name,
        }),
      });

      const data = await response.json();
      if (data.success) {
        setRecommendations(data.recommendations || []);
        setCurrentPage('recommendations');
      } else {
        setError(data.error || 'Error fetching recommendations');
      }
    } catch (err) {
      setError('Error connecting to server');
    } finally {
      setLoading(false);
    }
  };

  const toggleFavorite = (song) => {
    const exists = favorites.some(fav => fav.track_name === song.track_name);
    if (exists) {
      setFavorites(favorites.filter(fav => fav.track_name !== song.track_name));
    } else {
      setFavorites([...favorites, song]);
    }
  };

  const isFavorited = (song) => {
    return favorites.some(fav => fav.track_name === song.track_name);
  };

  return (
    <div className="flex h-screen bg-black text-white overflow-hidden">
      <Sidebar currentPage={currentPage} setCurrentPage={setCurrentPage} favCount={favorites.length} />
      
      <div className="flex-1 flex flex-col">
        <TopBar 
          searchQuery={searchQuery}
          onSearchChange={handleSearch}
          suggestions={suggestions}
          onSuggestionSelect={handleSelectSong}
          showSuggestions={showSuggestions}
          setShowSuggestions={setShowSuggestions}
        />
        
        <MainContent 
          currentPage={currentPage}
          loading={loading}
          error={error}
          selectedSong={selectedSong}
          recommendations={recommendations}
          featured={featured}
          favorites={favorites}
          onSelectSong={handleSelectSong}
          onToggleFavorite={toggleFavorite}
          isFavorited={isFavorited}
        />
      </div>

      <PlayerBar selectedSong={selectedSong} />
    </div>
  );
}