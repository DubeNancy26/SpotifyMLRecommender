import React from 'react';
import { Search, Play } from 'lucide-react';

export default function TopBar({
  searchQuery,
  onSearchChange,
  suggestions,
  onSuggestionSelect,
  showSuggestions,
  setShowSuggestions,
}) {
  return (
    <div className="bg-gradient-to-b from-gray-900 to-transparent h-24 px-8 flex items-center justify-between sticky top-0 z-40 border-b border-gray-800">
      <div className="flex-1 max-w-2xl">
        <div className="relative">
          <Search className="absolute left-4 top-3.5 w-5 h-5 text-gray-400" />
          <input
            type="text"
            placeholder="What do you want to listen to?"
            value={searchQuery}
            onChange={(e) => onSearchChange(e.target.value)}
            onFocus={() => setShowSuggestions(true)}
            className="w-full pl-12 pr-4 py-2.5 bg-gray-800 rounded-full text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-green-500"
          />
          {showSuggestions && suggestions.length > 0 && (
            <div className="absolute top-12 left-0 right-0 bg-gray-800 rounded-lg shadow-2xl z-50 max-h-96 overflow-y-auto">
              {suggestions.map((song, idx) => (
                <button
                  key={idx}
                  onClick={() => {
                    setShowSuggestions(false);
                    onSuggestionSelect(song);
                  }}
                  className="w-full px-4 py-3 hover:bg-gray-700 text-left transition-colors border-b border-gray-700 last:border-b-0 flex items-center gap-3 group"
                >
                  <Play className="w-4 h-4 text-green-500 opacity-0 group-hover:opacity-100" />
                  <div className="flex-1">
                    <p className="font-medium text-white">{song.track_name}</p>
                    <p className="text-sm text-gray-400">{song.artist_name}</p>
                  </div>
                </button>
              ))}
            </div>
          )}
        </div>
      </div>
    </div>
  );
}