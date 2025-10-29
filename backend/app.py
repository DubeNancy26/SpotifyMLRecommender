from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib
import os
import pandas as pd

app = Flask(__name__)
CORS(app)

# ============================================================
# Load Pre-trained Model and Data
# ============================================================

recommender_data = {
    'df': None,
    'model': None,
    'feature_columns': None,
    'track_col': None,
    'artist_col': None,
    'popularity_col': None
}

def load_model():
    """Load pre-trained model and data"""
    try:
        print("Loading trained model...")
        
        # Load data and model
        recommender_data['df'] = joblib.load('./models/processed_data.pkl')
        recommender_data['model'] = joblib.load('./models/knn_model.pkl')
        recommender_data['feature_columns'] = joblib.load('./models/feature_columns.pkl')
        
        df = recommender_data['df']
        
        # Auto-detect column names
        print("Auto-detecting column names...")
        
        # Find track/song name column
        track_options = ['track_name', 'Track Name', 'song_name', 'Song Name', 
                        'name', 'Name', 'TRACK_NAME', 'SONG_NAME']
        track_col = None
        for col in track_options:
            if col in df.columns:
                track_col = col
                break
        
        if not track_col:
            # Try partial match
            for col in df.columns:
                if 'track' in col.lower() or 'song' in col.lower() or 'name' in col.lower():
                    if 'artist' not in col.lower():
                        track_col = col
                        break
        
        # Find artist column
        artist_options = ['artist_name', 'Artist Name', 'artist', 'Artist',
                         'ARTIST_NAME', 'ARTIST']
        artist_col = None
        for col in artist_options:
            if col in df.columns:
                artist_col = col
                break
        
        if not artist_col:
            # Try partial match
            for col in df.columns:
                if 'artist' in col.lower():
                    artist_col = col
                    break
        
        # Find popularity column (optional)
        popularity_options = ['popularity', 'Popularity', 'POPULARITY', 'streams', 'Streams']
        popularity_col = None
        for col in popularity_options:
            if col in df.columns:
                popularity_col = col
                break
        
        if not popularity_col:
            for col in df.columns:
                if 'popular' in col.lower() or 'stream' in col.lower():
                    popularity_col = col
                    break
        
        recommender_data['track_col'] = track_col
        recommender_data['artist_col'] = artist_col
        recommender_data['popularity_col'] = popularity_col
        
        print(f"✅ Loaded model and data successfully — {len(df)} songs available")
        print(f"   Track column: {track_col}")
        print(f"   Artist column: {artist_col}")
        print(f"   Popularity column: {popularity_col}")
        
        return True
        
    except Exception as e:
        print(f"❌ Error loading model/data: {e}")
        return False

# Load model on startup
if not load_model():
    print("⚠️ Model loading failed, API will return errors")

# ============================================================
# API Endpoints
# ============================================================

@app.route('/api/recommend', methods=['POST'])
def get_recommendations():
    """Get song recommendations"""
    try:
        data = request.json
        song_name = data.get('song_name', '').strip()
        artist_name = data.get('artist_name', '').strip()
        
        if not song_name:
            return jsonify({'error': 'Song name is required'}), 400
        
        if not recommender_data['df'] is not None:
            return jsonify({'error': 'Model not loaded'}), 500
        
        df = recommender_data['df']
        model = recommender_data['model']
        feature_cols = recommender_data['feature_columns']
        track_col = recommender_data['track_col']
        artist_col = recommender_data['artist_col']
        
        # Find the song
        mask = df[track_col].str.lower() == song_name.lower()
        if artist_name:
            mask = mask & (df[artist_col].str.lower() == artist_name.lower())
        
        matching = df[mask]
        
        if len(matching) == 0:
            return jsonify({
                'error': f"Song '{song_name}' not found in database",
                'suggestions': df[track_col].head(10).tolist()
            }), 404
        
        # Get the first match
        song_idx = matching.index[0]
        song_vector = df[feature_cols].iloc[song_idx].values.reshape(1, -1)
        
        # Find k+1 neighbors (including the song itself)
        distances, indices = model.kneighbors(song_vector, n_neighbors=6)
        
        # Build recommendations (skip first which is the query song)
        recommendations = []
        for i, idx in enumerate(indices[0][1:]):
            rec = df.iloc[idx]
            distance = distances[0][i+1]
            similarity = round((1 / (1 + distance)) * 100, 2)
            
            recommendations.append({
                'track_name': str(rec[track_col]),
                'artist_name': str(rec[artist_col]),
                'distance': float(distance),
                'similarity_score': similarity
            })
        
        return jsonify({
            'success': True,
            'query_song': song_name,
            'recommendations': recommendations
        }), 200
    
    except Exception as e:
        print(f"Error in /api/recommend: {e}")
        import traceback
        traceback.print_exc()
        return jsonify({'error': str(e)}), 500

@app.route('/api/search', methods=['GET'])
def search_songs():
    """Search for songs in database"""
    try:
        query = request.args.get('q', '').lower().strip()
        
        if len(query) < 2:
            return jsonify({'songs': []}), 200
        
        if recommender_data['df'] is None:
            return jsonify({'songs': []}), 200
        
        df = recommender_data['df']
        track_col = recommender_data['track_col']
        artist_col = recommender_data['artist_col']
        
        # Search by track name or artist
        results = df[
            (df[track_col].str.lower().str.contains(query, na=False)) |
            (df[artist_col].str.lower().str.contains(query, na=False))
        ][[track_col, artist_col]].drop_duplicates().head(15)
        
        songs = [
            {
                'track_name': str(row[track_col]),
                'artist_name': str(row[artist_col])
            }
            for _, row in results.iterrows()
        ]
        
        return jsonify({'songs': songs}), 200
    
    except Exception as e:
        print(f"Error in /api/search: {e}")
        import traceback
        traceback.print_exc()
        return jsonify({'songs': []}), 200

@app.route('/api/featured-songs', methods=['GET'])
def featured_songs():
    """Get featured/trending songs"""
    try:
        if recommender_data['df'] is None:
            return jsonify({'songs': []}), 200
        
        df = recommender_data['df']
        track_col = recommender_data['track_col']
        artist_col = recommender_data['artist_col']
        popularity_col = recommender_data['popularity_col']
        
        # Get top songs by popularity
        if popularity_col and popularity_col in df.columns:
            top_songs = df.nlargest(10, popularity_col)
        else:
            # If no popularity column, just get first 10
            top_songs = df.head(10)
        
        featured = [
            {
                'track_name': str(row[track_col]),
                'artist_name': str(row[artist_col]),
                'popularity': int(row[popularity_col]) if popularity_col and popularity_col in df.columns else 0
            }
            for _, row in top_songs.iterrows()
        ]
        
        return jsonify({'songs': featured}), 200
    
    except Exception as e:
        print(f"Error in /api/featured-songs: {e}")
        import traceback
        traceback.print_exc()
        return jsonify({'songs': []}), 200

@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    model_loaded = recommender_data['df'] is not None
    
    return jsonify({
        'status': 'healthy' if model_loaded else 'model_not_loaded',
        'songs_loaded': len(recommender_data['df']) if model_loaded else 0,
        'model_type': 'KNN'
    }), 200

# ============================================================
# Main
# ============================================================

if __name__ == '__main__':
    print("\n")
    print("="*60)
    print("🎵 Bollywood KNN Recommendation API Server Starting...")
    print("="*60)
    
    if recommender_data['df'] is not None:
        print(f"📊 Loaded {len(recommender_data['df'])} songs")
        print(f"🔧 Model: KNN (k=6)")
        print(f"🔗 Track column: {recommender_data['track_col']}")
        print(f"🔗 Artist column: {recommender_data['artist_col']}")
    
    print(f"🌐 Server: http://localhost:5000")
    print("\n📡 Endpoints:")
    print("   POST   /api/recommend          - Get recommendations")
    print("   GET    /api/search?q=<query>   - Search songs")
    print("   GET    /api/featured-songs     - Get trending songs")
    print("   GET    /health                 - Health check")
    print("\n")
    
    app.run(debug=True, host='0.0.0.0', port=5000)