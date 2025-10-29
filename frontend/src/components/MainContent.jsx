import React from 'react';
import HomePage from './pages/HomePage';
import RecommendationsPage from './pages/RecommendationsPage';
import FavoritesPage from './pages/FavoritesPage';

export default function MainContent({
  currentPage,
  loading,
  error,
  selectedSong,
  recommendations,
  featured,
  favorites,
  onSelectSong,
  onToggleFavorite,
  isFavorited,
}) {
  return (
    <div className="flex-1 overflow-y-auto">
      {currentPage === 'home' && <HomePage featured={featured} onSelectSong={onSelectSong} />}
      
      {currentPage === 'recommendations' && (
        <RecommendationsPage
          loading={loading}
          error={error}
          selectedSong={selectedSong}
          recommendations={recommendations}
          onToggleFavorite={onToggleFavorite}
          isFavorited={isFavorited}
        />
      )}
      
      {currentPage === 'favorites' && (
        <FavoritesPage
          favorites={favorites}
          onToggleFavorite={onToggleFavorite}
        />
      )}
    </div>
  );
}