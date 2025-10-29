import React from 'react';
import { Play, Heart } from 'lucide-react';

export default function FavoritesPage({ favorites, onToggleFavorite }) {
  return (
    <div className="p-8">
      <h2 className="text-3xl font-bold mb-6">Your Liked Songs</h2>
      {favorites.length === 0 ? (
        <div className="flex flex-col items-center justify-center py-20">
          <Heart className="w-16 h-16 text-gray-600 mb-4" />
          <p className="text-gray-400 text-lg">No liked songs yet</p>
          <p className="text-gray-500">Heart songs to save them here</p>
        </div>
      ) : (
        <div className="space-y-3">
          {favorites.map((song, idx) => (
            <div
              key={idx}
              className="group bg-gray-800 hover:bg-gray-700 rounded-lg p-4 transition-all flex items-center gap-4 cursor-pointer"
            >
              <div className="text-2xl font-bold text-green-500 w-8">{idx + 1}</div>
              
              <div className="bg-gradient-to-br from-purple-500 to-pink-500 rounded-md p-4 w-16 h-16 flex items-center justify-center flex-shrink-0">
                <span className="text-2xl">🎵</span>
              </div>

              <div className="flex-1 min-w-0">
                <p className="font-bold text-white line-clamp-1">{song.track_name}</p>
                <p className="text-sm text-gray-400">{song.artist_name}</p>
              </div>

              <button
                onClick={() => onToggleFavorite(song)}
                className="p-2 text-green-500 hover:text-green-600 transition-colors"
              >
                <Heart className="w-5 h-5 fill-current" />
              </button>

              <button className="p-3 rounded-full bg-green-500 hover:bg-green-600 transition-all">
                <Play className="w-5 h-5 text-black fill-black" />
              </button>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}
