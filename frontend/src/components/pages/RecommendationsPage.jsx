import React from 'react';
import { Play, Heart, MoreHorizontal } from 'lucide-react';

export default function RecommendationsPage({
  loading,
  error,
  selectedSong,
  recommendations,
  onToggleFavorite,
  isFavorited,
}) {
  return (
    <div className="p-8">
      {loading && (
        <div className="flex flex-col items-center justify-center py-20">
          <div className="relative w-16 h-16 mb-6">
            <div className="absolute inset-0 rounded-full bg-gradient-to-r from-green-500 to-blue-500 opacity-75 animate-pulse"></div>
            <div className="absolute inset-0 flex items-center justify-center">
              <div className="w-16 h-16 border-4 border-green-500 border-t-transparent rounded-full animate-spin"></div>
            </div>
          </div>
          <p className="text-gray-300 animate-pulse">Searching for similar songs...</p>
        </div>
      )}

      {!loading && selectedSong && (
        <div>
          <div className="mb-8 p-6 bg-gradient-to-r from-green-500/20 to-blue-500/20 rounded-lg border border-green-500/50">
            <p className="text-sm text-gray-300 mb-2">Now Recommending Based On</p>
            <p className="text-2xl font-bold text-white">{selectedSong.track_name}</p>
            <p className="text-lg text-gray-300">{selectedSong.artist_name}</p>
          </div>

          {error && (
            <div className="mb-6 p-4 bg-red-500/20 border border-red-500/50 rounded-lg text-red-300">
              {error}
            </div>
          )}

          <h2 className="text-3xl font-bold mb-6">Recommended Songs</h2>
          <div className="space-y-3">
            {recommendations.map((song, idx) => (
              <div
                key={idx}
                className="group bg-gray-800 hover:bg-gray-700 rounded-lg p-4 transition-all flex items-center gap-4 cursor-pointer"
              >
                <div className="text-2xl font-bold text-green-500 w-8">{idx + 1}</div>
                
                <div className="bg-gradient-to-br from-purple-500 to-pink-500 rounded-md p-4 w-16 h-16 flex items-center justify-center flex-shrink-0">
                  <span className="text-2xl">🎵</span>
                </div>

                <div className="flex-1 min-w-0">
                  <p className="font-bold text-white line-clamp-1 group-hover:text-green-400">{song.track_name}</p>
                  <p className="text-sm text-gray-400">{song.artist_name}</p>
                  <div className="mt-2 flex items-center gap-2">
                    <div className="flex-1 h-1 bg-gray-600 rounded-full overflow-hidden max-w-xs">
                      <div
                        className="h-full bg-gradient-to-r from-green-500 to-blue-500"
                        style={{ width: `${song.similarity_score}%` }}
                      ></div>
                    </div>
                    <span className="text-xs text-green-400 font-semibold">{song.similarity_score}%</span>
                  </div>
                </div>

                <button
                  onClick={() => onToggleFavorite(song)}
                  className="p-2 hover:text-green-500 transition-colors"
                >
                  <Heart className="w-5 h-5" fill={isFavorited(song) ? 'currentColor' : 'none'} />
                </button>

                <button className="p-3 rounded-full bg-green-500 hover:bg-green-600 transition-all opacity-0 group-hover:opacity-100">
                  <Play className="w-5 h-5 text-black fill-black" />
                </button>

                <button className="p-2 text-gray-400 hover:text-white">
                  <MoreHorizontal className="w-5 h-5" />
                </button>
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  );
}

