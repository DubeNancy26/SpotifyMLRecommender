import React from 'react';
import { Home, Compass, Heart, Plus, LogOut, Zap } from 'lucide-react';

export default function Sidebar({ currentPage, setCurrentPage, favCount }) {
  return (
    <div className="w-64 bg-gradient-to-b from-gray-900 to-black border-r border-gray-800 flex flex-col">
      {/* Logo */}
      <div className="p-6 flex items-center gap-2">
        <div className="w-8 h-8 bg-green-500 rounded-full flex items-center justify-center">
          <Zap className="w-5 h-5 text-black" />
        </div>
        <span className="text-2xl font-bold bg-gradient-to-r from-green-400 to-blue-500 bg-clip-text text-transparent">
          Bollywood
        </span>
      </div>

      {/* Navigation */}
      <nav className="flex-1 px-4 space-y-4">
        <button
          onClick={() => setCurrentPage('home')}
          className={`w-full flex items-center gap-4 px-4 py-3 rounded-lg transition-all ${
            currentPage === 'home'
              ? 'bg-green-500 text-black'
              : 'text-gray-300 hover:text-white hover:bg-gray-800'
          }`}
        >
          <Home className="w-5 h-5" />
          <span className="font-semibold">Home</span>
        </button>

        <button
          onClick={() => setCurrentPage('search')}
          className={`w-full flex items-center gap-4 px-4 py-3 rounded-lg transition-all ${
            currentPage === 'search'
              ? 'bg-green-500 text-black'
              : 'text-gray-300 hover:text-white hover:bg-gray-800'
          }`}
        >
          <Compass className="w-5 h-5" />
          <span className="font-semibold">Discover</span>
        </button>

        <button
          onClick={() => setCurrentPage('favorites')}
          className={`w-full flex items-center gap-4 px-4 py-3 rounded-lg transition-all ${
            currentPage === 'favorites'
              ? 'bg-green-500 text-black'
              : 'text-gray-300 hover:text-white hover:bg-gray-800'
          }`}
        >
          <Heart className="w-5 h-5" fill={currentPage === 'favorites' ? 'currentColor' : 'none'} />
          <span className="font-semibold">Liked Songs ({favCount})</span>
        </button>

        <hr className="border-gray-700" />

        {/* Playlists */}
        <div className="text-xs text-gray-400 font-semibold px-4 py-2">PLAYLISTS</div>
        <button className="w-full flex items-center gap-4 px-4 py-3 rounded-lg text-gray-300 hover:text-white hover:bg-gray-800 transition-all">
          <Plus className="w-5 h-5" />
          <span>Create Playlist</span>
        </button>
      </nav>

      {/* Footer */}
      <div className="p-4 border-t border-gray-800">
        <button className="w-full flex items-center gap-4 px-4 py-3 rounded-lg text-gray-300 hover:text-white hover:bg-gray-800 transition-all">
          <LogOut className="w-5 h-5" />
          <span className="text-sm">Sign Out</span>
        </button>
      </div>
    </div>
  );
}