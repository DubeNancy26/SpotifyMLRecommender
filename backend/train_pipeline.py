"""
============================================================
Complete Training Pipeline
Executes all steps: Data Loading → Cleaning → Preprocessing → Model Training
============================================================
"""

from data_processor import DataPreprocessor
from knn_trainer import KNNRecommender
import sys
import traceback
import os


def main():
    print("\n" + "=" * 60)
    print("🎵 BOLLYWOOD SONG RECOMMENDATION SYSTEM")
    print("🔧 COMPLETE TRAINING PIPELINE")
    print("=" * 60)

    try:
        # =====================================================
        # 📊 PHASE 1: DATA PREPROCESSING
        # =====================================================
        print("\n[PHASE 1] DATA PREPROCESSING")
        print("-" * 60)

        # ✅ Correct dataset path (relative to backend/)
        dataset_path = os.path.join(os.path.dirname(__file__), 'data', 'data.csv')

        processor = DataPreprocessor(dataset_path)
        processor.load_data()
        processor.explore_data()
        processor.clean_data()
        processor.normalize_features()
        processor.save_processed_data('./models/processed_data.pkl')

        # =====================================================
        # 🤖 PHASE 2: MODEL TRAINING
        # =====================================================
        print("\n[PHASE 2] MODEL TRAINING")
        print("-" * 60)

        recommender = KNNRecommender()
        recommender.load_processed_data()
        recommender.train_knn_model(n_neighbors=6)
        recommender.save_model('./models/knn_model.pkl')

        # =====================================================
        # 🧪 PHASE 3: TESTING MODEL
        # =====================================================
        print("\n[PHASE 3] TESTING MODEL")
        print("-" * 60)

        # ✅ Match column names dynamically
        if 'song_name' in recommender.df.columns and 'artist_name' in recommender.df.columns:
            test_songs = recommender.df[['song_name', 'artist_name']].sample(3, random_state=42)
        elif 'Track Name' in recommender.df.columns and 'Artist Name' in recommender.df.columns:
            test_songs = recommender.df[['Track Name', 'Artist Name']].sample(3, random_state=42)
        else:
            print("⚠ Could not find expected song/artist columns in dataset.")
            return 1

        for idx, row in test_songs.iterrows():
            song = row.get('song_name') or row.get('Track Name')
            artist = row.get('artist_name') or row.get('Artist Name')
            recs, _ = recommender.get_recommendations(song, artist)

            print(f"\n🎶 Query: {song} - {artist}")
            if recs:
                for i, rec in enumerate(recs, 1):
                    print(f"   {i}. {rec['track_name']} - {rec['artist_name']} "
                          f"(Similarity: {rec['similarity_score']}%)")
            else:
                print("   ⚠ No recommendations found for this track.")

        # =====================================================
        # ✅ COMPLETION SUMMARY
        # =====================================================
        print("\n" + "=" * 60)
        print("✅ TRAINING PIPELINE COMPLETED SUCCESSFULLY!")
        print("=" * 60)
        print("\n📁 Generated Files:")
        print("   ✓ ./models/processed_data.pkl")
        print("   ✓ ./models/scaler.pkl")
        print("   ✓ ./models/feature_columns.pkl")
        print("   ✓ ./models/knn_model.pkl")
        print("\n🚀 Ready for deployment!")
        print("   To start API: python app.py")

        return 0

    except Exception as e:
        print(f"\n❌ ERROR OCCURRED: {str(e)}")
        traceback.print_exc()
        return 1


if __name__ == "__main__":
    sys.exit(main())
