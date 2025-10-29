import pandas as pd
import numpy as np
from sklearn.neighbors import NearestNeighbors
import joblib
import os

class KNNRecommender:
    def __init__(self):
        """Initialize KNN recommender"""
        self.model = None
        self.df = None
        self.scaler = None
        self.feature_columns = None
        
    def load_processed_data(self):
        """Load preprocessed data"""
        print("[STEP 1] Loading preprocessed data...")
        
        self.df = joblib.load('../models/processed_data.pkl')
        self.scaler = joblib.load('../models/scaler.pkl')
        self.feature_columns = joblib.load('../models/feature_columns.pkl')
        
        print(f"✓ Loaded {len(self.df)} songs")
        print(f"✓ Using {len(self.feature_columns)} audio features")
        
        return True
    
    def train_knn_model(self, n_neighbors=6):
        """
        Train KNN model
        """
        print("\n[STEP 2] Training KNN Model...")
        print(f"  ℹ Configuration:")
        print(f"    - n_neighbors: {n_neighbors}")
        print(f"    - metric: Euclidean distance")
        print(f"    - algorithm: auto")
        
        # Extract feature vectors
        X = self.df[self.feature_columns].values
        
        # Train KNN model
        self.model = NearestNeighbors(
            n_neighbors=n_neighbors,
            metric='euclidean',
            algorithm='auto'
        )
        self.model.fit(X)
        
        print(f"\n✓ KNN Model trained successfully!")
        print(f"  - Training data points: {len(self.df)}")
        print(f"  - Features used: {len(self.feature_columns)}")
        
        return True
    
    def save_model(self, model_path='../models/knn_model.pkl'):
        """Save trained model"""
        print(f"\n[STEP 3] Saving trained model...")
        os.makedirs(os.path.dirname(model_path), exist_ok=True)
        joblib.dump(self.model, model_path)
        print(f"✓ Model saved to {model_path}")
        return True
    
    def get_recommendations(self, song_name, artist_name=None, k=5):
        """
        Get song recommendations
        
        Parameters:
        - song_name: Name of the song to find similar songs for
        - artist_name: (optional) Artist name for better matching
        - k: Number of recommendations (default: 5)
        """
        # Find matching song
        if artist_name:
            matching_songs = self.df[
                (self.df['song_name'].str.lower() == song_name.lower()) &
                (self.df['artist_name'].str.lower() == artist_name.lower())
            ]
        else:
            matching_songs = self.df[
                self.df['song_name'].str.lower() == song_name.lower()
            ]
        
        if len(matching_songs) == 0:
            return None, f"❌ Song '{song_name}' not found in database"
        
        # Get the first match
        song_idx = matching_songs.index[0]
        song_vector = self.df[self.feature_columns].iloc[song_idx].values.reshape(1, -1)
        
        # Find k+1 nearest neighbors (including the song itself)
        distances, indices = self.model.kneighbors(song_vector, n_neighbors=k+1)
        
        # Remove the first result (the song itself)
        recommendations = []
        for i, idx in enumerate(indices[0][1:]):
            rec_song = self.df.iloc[idx]
            recommendations.append({
                'track_name': rec_song['song_name'],
                'artist_name': rec_song['artist_name'],
                'distance': float(distances[0][i+1]),
                'similarity_score': round((1 / (1 + distances[0][i+1])) * 100, 2)
            })
        
        return recommendations, song_idx
    
    def get_model_info(self):
        """Return model information"""
        return {
            'total_songs': len(self.df),
            'features': self.feature_columns,
            'model_type': 'K-Nearest Neighbors',
            'k_value': 6,
            'metric': 'Euclidean Distance'
        }

# ============================================
# TRAINING AND TESTING PIPELINE
# ============================================
if __name__ == "__main__":
    print("="*60)
    print("🎶 BOLLYWOOD SONG RECOMMENDATION - KNN MODEL TRAINING 🎶")
    print("="*60)
    
    recommender = KNNRecommender()
    recommender.load_processed_data()
    recommender.train_knn_model(n_neighbors=6)
    recommender.save_model()
    
    print("\n" + "="*60)
    print("🧪 TESTING MODEL")
    print("="*60)
    
    # Test with first 3 songs in dataset
    test_songs = recommender.df[['song_name', 'artist_name']].head(3)
    
    for idx, row in test_songs.iterrows():
        recs, msg = recommender.get_recommendations(row['song_name'], row['artist_name'])
        
        print(f"\n📀 Query Song: {row['song_name']} - {row['artist_name']}")
        if recs is None:
            print(msg)
        else:
            print("Recommendations:")
            for i, rec in enumerate(recs, 1):
                print(f"  {i}. {rec['track_name']} - {rec['artist_name']} (Similarity: {rec['similarity_score']}%)")
    
    print("\n" + "="*60)
    print("✅ TRAINING COMPLETE - Model saved and ready for deployment!")
    print("="*60)
