import pandas as pd
from pathlib import Path

class CSVDataLoader:
    def __init__(self):
        self.data_dir = Path(__file__).parent.parent / 'data'
        
    def load_artists(self):
        """Load artists data from CSV"""
        return pd.read_csv(self.data_dir / 'artists.csv')
    
    def load_songs(self):
        """Load songs data from CSV"""
        return pd.read_csv(self.data_dir / 'songs.csv')
    
    def load_ratings(self):
        """Load ratings data from CSV"""
        return pd.read_csv(self.data_dir / 'ratings.csv')
    
    def get_merged_data(self):
        """Merge all data sources"""
        artists = self.load_artists()
        songs = self.load_songs()
        ratings = self.load_ratings()
        
        # Merge songs with artists
        songs_with_artists = pd.merge(
            songs,
            artists,
            on='artist_id',
            how='left'
        )
        
        # Merge with ratings if needed
        full_data = pd.merge(
            songs_with_artists,
            ratings,
            on='song_id',
            how='left'
        )
        
        return full_data