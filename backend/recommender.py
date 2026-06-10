import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.preprocessing import MinMaxScaler
from database import CSVDataLoader
from urllib.parse import quote

class MusicRecommender:
    def __init__(self):
        self.loader = CSVDataLoader()
        self.audio_features = [
            'danceability', 'energy', 'valence', 
            'tempo', 'loudness', 'acousticness', 
            'instrumentalness'
        ]
        
    def prepare_data(self):
        """Load and prepare the data"""
        data = self.loader.get_merged_data()
        
        # Normalize features
        features = data[self.audio_features]
        scaler = MinMaxScaler()
        features[['tempo', 'loudness']] = scaler.fit_transform(
            features[['tempo', 'loudness']]
        )
        
        return data, features
    
    def train_model(self):
        """Compute similarity matrix"""
        data, features = self.prepare_data()
        similarity_matrix = cosine_similarity(features)
        return data, similarity_matrix
    
    def _create_song_identifier(self, track_name, artist_name):
        """Helper to create consistent song identifiers"""
        return f"{track_name.strip().lower()}_{artist_name.strip().lower()}"
    
    def get_spotify_link(self, track_name, artist_name):
        """
        Generate a Spotify search URL for the track
        Args:
            track_name (str): Name of the track
            artist_name (str): Name of the artist
        Returns:
            str: Spotify search URL
        """
        query = f"{track_name} {artist_name}"
        encoded_query = quote(query)
        return f"https://open.spotify.com/search/{encoded_query}"
    
    def get_recommendations(self, track_name, artist_name, n_recommendations=5):
        """Get recommendations for a track with no duplicates"""
        data, similarity_matrix = self.train_model()
        
        try:
            # Find the song index
            song_idx = data[
                (data['track_name'].str.lower() == track_name.lower()) & 
                (data['artist_name'].str.lower() == artist_name.lower())
            ].index[0]
            
            # Get similarity scores
            sim_scores = list(enumerate(similarity_matrix[song_idx]))
            
            # Sort by similarity and filter duplicates
            seen = set()
            unique_recommendations = []
            
            # Add the query song to seen set to avoid recommending it
            query_identifier = self._create_song_identifier(track_name, artist_name)
            seen.add(query_identifier)
            
            for idx, score in sorted(sim_scores, key=lambda x: x[1], reverse=True):
                track = data.iloc[idx]['track_name']
                artist = data.iloc[idx]['artist_name']
                song_identifier = self._create_song_identifier(track, artist)
                
                # Only add if we haven't seen this song before
                if song_identifier not in seen:
                    seen.add(song_identifier)
                    unique_recommendations.append((idx, score))
                    
                    # Stop when we have enough recommendations
                    if len(unique_recommendations) >= n_recommendations:
                        break
            
            # Prepare the results DataFrame
            if unique_recommendations:
                rec_indices = [idx for idx, _ in unique_recommendations]
                recommendations = data.iloc[rec_indices][[
                    'track_name', 'artist_name'
                ]].copy()
                
                recommendations['similarity'] = [
                    score for _, score in unique_recommendations
                ]
                
                return recommendations.reset_index(drop=True)
            else:
                return pd.DataFrame()  # Return empty if no unique recommendations
                
        except IndexError:
            return pd.DataFrame()  # Return empty if song not found
    
    def get_all_unique_songs(self):
        """Get all unique songs in the database"""
        data, _ = self.train_model()
        unique_songs = data.drop_duplicates(
            subset=['track_name', 'artist_name'],
            keep='first'
        )[['track_name', 'artist_name']]
        return unique_songs