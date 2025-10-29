import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.impute import SimpleImputer
import joblib
import os

class DataPreprocessor:
    def __init__(self, dataset_path='./data/data.csv'):
        """Initialize preprocessor and load dataset"""
        self.dataset_path = dataset_path
        self.df = None
        self.scaler = StandardScaler()
        self.feature_columns = None

    def load_data(self):
        """Load and initial exploration"""
        print("[STEP 1] Loading Bollywood dataset...")
        self.df = pd.read_csv(self.dataset_path)
        print(f"✓ Loaded {len(self.df)} songs")
        print(f"✓ Dataset shape: {self.df.shape}")
        print(f"\nColumn names:\n{self.df.columns.tolist()}")
        return self.df

    def explore_data(self):
        """Explore dataset structure"""
        print("\n[STEP 2] Exploring dataset...")
        print(f"\nFirst few rows:\n{self.df.head()}")
        print(f"\nData types:\n{self.df.dtypes}")
        print(f"\nMissing values:\n{self.df.isnull().sum()}")
        print(f"\nBasic statistics:\n{self.df.describe()}")

    def clean_data(self):
        """Clean and prepare data"""
        print("\n[STEP 3] Cleaning data...")

        # Define numeric audio features from your dataset
        self.feature_columns = [
            'energy', 'danceability', 'acousticness', 'valence',
            'tempo', 'loudness', 'speechiness', 'instrumentalness',
            'liveness', 'key'
        ]

        # Confirm available features in your dataset
        available_features = [col for col in self.feature_columns if col in self.df.columns]
        print(f"✓ Found {len(available_features)} audio features: {available_features}")
        self.feature_columns = available_features

        # Handle missing values for numeric columns
        imputer = SimpleImputer(strategy='mean')
        self.df[self.feature_columns] = imputer.fit_transform(self.df[self.feature_columns])

        # Drop rows missing essential song info
        self.df = self.df.dropna(subset=['song_name', 'artist_name'])

        print(f"✓ Cleaned data. Remaining songs: {len(self.df)}")
        return self.df

    def normalize_features(self):
        """Normalize audio features using StandardScaler"""
        print("\n[STEP 4] Normalizing audio features...")
        print("  ℹ Using StandardScaler: mean=0, std=1")
        self.df[self.feature_columns] = self.scaler.fit_transform(self.df[self.feature_columns])
        print("✓ Features normalized")
        return self.df

    def save_processed_data(self, output_path='./models/processed_data.pkl'):
        """Save processed data and scaler"""
        print("\n[STEP 5] Saving processed data...")

        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        joblib.dump(self.df, output_path)
        joblib.dump(self.scaler, './models/scaler.pkl')
        joblib.dump(self.feature_columns, './models/feature_columns.pkl')

        print(f"✓ Saved processed data to {output_path}")
        print(f"✓ Saved scaler to ./models/scaler.pkl")
        print(f"✓ Saved feature columns to ./models/feature_columns.pkl")
        return True

    def get_processed_data(self):
        """Return processed dataframe and scaler"""
        return self.df, self.scaler, self.feature_columns


# ===============================
# Run Preprocessing
# ===============================
if __name__ == "__main__":
    processor = DataPreprocessor('./data/data.csv')
    processor.load_data()
    processor.explore_data()
    processor.clean_data()
    processor.normalize_features()
    processor.save_processed_data()
