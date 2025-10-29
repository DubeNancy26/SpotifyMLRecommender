import React from 'react';
import { Play } from 'lucide-react';

export default function HomePage({ featured, onSelectSong }) {
  return (
    <div className="p-8">
      <div className="mb-12">
        <h2 className="text-3xl font-bold mb-6">Welcome back! 🎵</h2>
        <div className="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-6 gap-4">
          {featured.slice(0, 6).map((song, idx) => (
            <div
              key={idx}
              onClick={() => onSelectSong(song)}
              className="group bg-gradient-to-br from-purple-500 to-pink-500 rounded-lg p-4 cursor-pointer hover:shadow-lg hover:shadow-purple-500/50 transition-all transform hover:scale-105"
            >
              <div className="bg-black rounded-md p-3 mb-4 flex items-center justify-center h-20">
                <span className="text-3xl">🎵</span>
              </div>
              <p className="font-bold text-white line-clamp-2 group-hover:text-green-400">{song.track_name}</p>
              <p className="text-sm text-gray-200">{song.artist_name}</p>
            </div>
          ))}
        </div>
      </div>

      <div>
        <h2 className="text-3xl font-bold mb-6">Recently Played</h2>
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
          {featured.slice(6, 12).map((song, idx) => (
            <div
              key={idx}
              onClick={() => onSelectSong(song)}
              className="group bg-gray-800 rounded-lg p-4 hover:bg-gray-700 transition-all cursor-pointer"
            >
              <div className="relative mb-4">
                <div className="bg-gradient-to-br from-green-500 to-blue-500 rounded-md aspect-square flex items-center justify-center">
                  <span className="text-4xl">🎤</span>
                </div>
                <button className="absolute bottom-2 right-2 bg-green-500 rounded-full p-3 opacity-0 group-hover:opacity-100 transition-all transform translate-y-2 group-hover:translate-y-0">
                  <Play className="w-5 h-5 text-black fill-black" />
                </button>
              </div>
              <p className="font-bold text-white line-clamp-1">{song.track_name}</p>
              <p className="text-sm text-gray-400">{song.artist_name}</p>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}