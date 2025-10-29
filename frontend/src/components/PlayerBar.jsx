import React from 'react';
import { Play, Shuffle, SkipBack, SkipForward, Repeat, Volume2 } from 'lucide-react';

export default function PlayerBar({ selectedSong }) {
  return (
    <div className="fixed bottom-0 left-0 right-0 bg-gradient-to-t from-black to-gray-900 border-t border-gray-800 px-4 py-4">
      <div className="flex items-center justify-between gap-4">
        {/* Song Info */}
        <div className="w-80 flex items-center gap-3">
          <div className="bg-gradient-to-br from-green-500 to-blue-500 rounded w-14 h-14 flex items-center justify-center flex-shrink-0">
            <span className="text-xl">🎵</span>
          </div>
          <div className="min-w-0">
            <p className="text-sm font-semibold text-white truncate">
              {selectedSong?.track_name || 'No song playing'}
            </p>
            <p className="text-xs text-gray-400 truncate">
              {selectedSong?.artist_name || 'Bollywood Recommender'}
            </p>
          </div>
        </div>

        {/* Player Controls */}
        <div className="flex-1 max-w-2xl">
          <div className="flex items-center justify-center gap-6 mb-2">
            <button className="text-gray-400 hover:text-white transition">
              <Shuffle className="w-4 h-4" />
            </button>
            <button className="text-gray-400 hover:text-white transition">
              <SkipBack className="w-4 h-4" />
            </button>
            <button className="bg-green-500 hover:bg-green-600 rounded-full p-3 transition">
              <Play className="w-4 h-4 text-black fill-black" />
            </button>
            <button className="text-gray-400 hover:text-white transition">
              <SkipForward className="w-4 h-4" />
            </button>
            <button className="text-gray-400 hover:text-white transition">
              <Repeat className="w-4 h-4" />
            </button>
          </div>
          <div className="flex items-center gap-2">
            <span className="text-xs text-gray-400">2:43</span>
            <div className="flex-1 h-1 bg-gray-600 rounded-full hover:h-2 transition cursor-pointer">
              <div className="h-full w-1/3 bg-green-500 rounded-full"></div>
            </div>
            <span className="text-xs text-gray-400">4:17</span>
          </div>
        </div>

        {/* Volume */}
        <div className="w-48 flex items-center justify-end gap-2">
          <Volume2 className="w-4 h-4 text-gray-400" />
          <div className="w-24 h-1 bg-gray-600 rounded-full">
            <div className="h-full w-2/3 bg-green-500 rounded-full"></div>
          </div>
        </div>
      </div>
    </div>
  );
}
