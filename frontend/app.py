import streamlit as st
import pandas as pd
from pathlib import Path
import sys

# Add backend to Python path
sys.path.append(str(Path(__file__).parent.parent / 'backend'))
from recommender import MusicRecommender

# Initialize recommender
recommender = MusicRecommender()

# Dark/light mode toggle
dark_mode = st.sidebar.toggle("🌙 Dark Mode", value=True)

# Musician images with reliable URLs from Unsplash
musician_images = [
    "https://images.unsplash.com/photo-1493225457124-a3eb161ffa5f?ixlib=rb-4.0.3&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D&auto=format&fit=crop&w=2070&q=80",
    "https://images.unsplash.com/photo-1511671782779-c97d3d27a1d4?ixlib=rb-4.0.3&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D&auto=format&fit=crop&w=2070&q=80",
    "https://images.unsplash.com/photo-1508700115892-45ecd05ae2ad?ixlib=rb-4.0.3&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D&auto=format&fit=crop&w=2069&q=80",
    "https://images.unsplash.com/photo-1511671782779-c97d3d27a1d4?ixlib=rb-4.0.3&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D&auto=format&fit=crop&w=2069&q=80",
    "https://images.unsplash.com/photo-1499415479124-43c32433a620?ixlib=rb-4.0.3&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D&auto=format&fit=crop&w=2038&q=80",
]

# Custom CSS with gradient theme
if dark_mode:
    theme_css = """
    <style>
        :root {
            --primary-gradient: linear-gradient(135deg, #6e8efb, #a777e3);
            --secondary-gradient: linear-gradient(135deg, #a777e3, #6e8efb);
            --card-gradient: linear-gradient(135deg, #2c3e50, #4ca1af);
            --text-color: #ffffff;
            --bg-color: #000000;
            --sidebar-gradient: linear-gradient(to bottom, #232526, #414345);
            --card-border: 1px solid rgba(255, 255, 255, 0.1);
            --select-bg: rgba(255, 255, 255, 0.1);
            --select-border: 1px solid rgba(255, 255, 255, 0.2);
            --feature-badge-bg: rgba(255, 255, 255, 0.1);
            --feature-badge-border: 1px solid rgba(255, 255, 255, 0.2);
            --feature-badge-text: #000000;
            --footer-bg: rgba(0, 0, 0, 0.2);
            --warning-box-text: #000000;
        }
    </style>
    """
else:
    theme_css = """
    <style>
        :root {
            --primary-gradient: linear-gradient(135deg, #6e8efb, #a777e3);
            --secondary-gradient: linear-gradient(135deg, #a777e3, #6e8efb);
            --card-gradient: linear-gradient(135deg, #f5f7fa, #c3cfe2);
            --text-color: #333333;
            --bg-color: linear-gradient(to right, #f5f7fa, #e4e7eb, #c3cfe2);
            --sidebar-gradient: linear-gradient(to bottom, #e0e5ec, #c3cfe2);
            --card-border: 1px solid rgba(0, 0, 0, 0.1);
            --select-bg: rgba(0, 0, 0, 0.05);
            --select-border: 1px solid rgba(0, 0, 0, 0.1);
            --feature-badge-bg: rgba(0, 0, 0, 0.05);
            --feature-badge-border: 1px solid rgba(0, 0, 0, 0.1);
            --feature-badge-text: #333333;
            --footer-bg: rgba(0, 0, 0, 0.05);
            --warning-box-text: #000000;
        }
    </style>
    """

st.markdown(theme_css, unsafe_allow_html=True)

# Common CSS styles
st.markdown(f"""
<style>
    .main {{
        background: var(--bg-color);
        color: var(--text-color);
    }}
    
    .sidebar .sidebar-content {{
        background: var(--sidebar-gradient);
    }}
    
    h1 {{
        background: var(--primary-gradient);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        font-weight: 800;
        margin-bottom: 0.5em;
    }}
    
    .stButton>button {{
        background: var(--primary-gradient);
        color: white;
        border: none;
        border-radius: 12px;
        padding: 12px 24px;
        width: 100%;
        font-weight: 600;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        transition: all 0.3s ease;
    }}
    
    .stButton>button:hover {{
        transform: translateY(-2px);
        box-shadow: 0 6px 8px rgba(0, 0, 0, 0.15);
    }}
    
    .stSelectbox>div>div>select {{
        background-color: var(--select-bg);
        color: var(--text-color);
        border-radius: 8px;
        border: var(--select-border);
    }}
    
    .recommendation-card {{
        background: var(--card-gradient);
        border-radius: 12px;
        padding: 20px;
        margin-bottom: 20px;
        box-shadow: 0 8px 15px rgba(0, 0, 0, 0.2);
        transition: all 0.3s ease;
        border: var(--card-border);
    }}
    
    .recommendation-card:hover {{
        transform: translateY(-5px);
        box-shadow: 0 12px 20px rgba(0, 0, 0, 0.3);
    }}
    
    .recommendation-card h3 {{
        color: white !important;
        margin-bottom: 5px;
    }}
    
    .recommendation-card p {{
        color: rgba(255, 255, 255, 0.8) !important;
        margin-top: 0;
    }}
    
    .similarity-score {{
        background: var(--secondary-gradient);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: bold;
        font-size: 1.1em;
    }}
    
    .warning-box {{
        background: linear-gradient(135deg, #ff9a9e, #fad0c4);
        color: var(--warning-box-text);
        padding: 12px;
        border-radius: 8px;
        margin-bottom: 20px;
        border-left: 5px solid #ff4757;
    }}
    
    .feature-badge {{
        display: inline-block;
        background: var(--feature-badge-bg);
        padding: 4px 10px;
        border-radius: 20px;
        margin: 3px;
        font-size: 0.8em;
        border: var(--feature-badge-border);
        color: var(--feature-badge-text) !important;
    }}
    
    .features-title {{
        color: var(--feature-badge-text) !important;
    }}
    
    .footer {{
        text-align: center;
        padding: 20px;
        margin-top: 40px;
        background: var(--footer-bg);
        border-radius: 8px;
    }}
    
    .musician-grid {{
        display: grid;
        grid-template-columns: repeat(auto-fill, minmax(150px, 1fr));
        gap: 15px;
        margin: 20px 0;
    }}
    
    .musician-card {{
        border-radius: 10px;
        overflow: hidden;
        box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
        transition: transform 0.3s ease;
    }}
    
    .musician-card:hover {{
        transform: scale(1.05);
    }}
    
    .musician-img {{
        width: 100%;
        height: 150px;
        object-fit: cover;
    }}
    
    .images-container {{
        margin-bottom: 40px;
    }}
    
    .spotify-button {{
        background: #1DB954 !important;
        color: white !important;
        border: none !important;
        border-radius: 12px !important;
        padding: 8px 16px !important;
        margin-top: 10px !important;
        font-weight: 600 !important;
        display: flex !important;
        align-items: center !important;
        gap: 8px !important;
        cursor: pointer !important;
        width: fit-content !important;
    }}
    
    .spotify-button:hover {{
        background: #1ED760 !important;
        transform: scale(1.02) !important;
    }}
</style>
""", unsafe_allow_html=True)

# App title and description
st.title('🎧 Smart Music Recommender')
st.markdown(f"""
<p style='text-align: center; color: {'rgba(255, 255, 255, 0.7)' if dark_mode else 'rgba(0, 0, 0, 0.6)'}; font-size: 1.1em;'>
Discover unique songs similar to your favorites through advanced audio analysis
</p>
""", unsafe_allow_html=True)

# Display musician images in a grid without names
with st.container():
    st.markdown("### 🎤 Featured Artists")
    cols = st.columns(5)
    for i, col in enumerate(cols):
        with col:
            st.markdown(f"""
            <div class="musician-card">
                <img src="{musician_images[i]}" class="musician-img">
            </div>
            """, unsafe_allow_html=True)

# Add extra space between images and button
st.markdown("<div class='images-container'></div>", unsafe_allow_html=True)

# Load all unique songs for dropdowns
@st.cache_data
def load_unique_songs():
    return recommender.get_all_unique_songs()

unique_songs = load_unique_songs()

# Sidebar for input
with st.sidebar:
    st.markdown(f"""
    <h2 style='background: linear-gradient(135deg, #6e8efb, #a777e3);
               -webkit-background-clip: text;
               -webkit-text-fill-color: transparent;'>
    🔍 Search Parameters
    </h2>
    """, unsafe_allow_html=True)
    
    # Song selection with autocomplete
    selected_song = st.selectbox(
        "Select a song",
        options=unique_songs.apply(
            lambda x: f"{x['track_name']} - {x['artist_name']}", 
            axis=1
        ),
        index=0
    )
    
    # Extract track and artist from selection
    if selected_song:
        track_name, artist_name = selected_song.split(" - ", 1)
    
    num_recommendations = st.slider(
        "Number of Recommendations", 
        min_value=1, 
        max_value=10, 
        value=5,
        help="Maximum number of unique recommendations to display"
    )
    
    st.markdown("---")
    st.markdown("<div class='features-title'>**🎛️ Audio Features Analyzed:**</div>", unsafe_allow_html=True)
    st.markdown("""
    <div style='display: flex; flex-wrap: wrap;'>
        <span class="feature-badge">🕺 Danceability</span>
        <span class="feature-badge">⚡ Energy</span>
        <span class="feature-badge">😊 Valence</span>
        <span class="feature-badge">🎵 Tempo</span>
        <span class="feature-badge">🔊 Loudness</span>
        <span class="feature-badge">🎸 Acousticness</span>
        <span class="feature-badge">🎹 Instrumentalness</span>
    </div>
    """, unsafe_allow_html=True)

# Main content
if st.button("✨ Find Similar Songs"):
    with st.spinner('Analyzing music features...'):
        recommendations = recommender.get_recommendations(
            track_name, 
            artist_name, 
            num_recommendations
        )
        
        if not recommendations.empty:
            found_count = len(recommendations)
            
            st.success(f"🎉 Found {found_count} unique recommendations similar to *'{track_name}'* by **{artist_name}**")
            
            if found_count < num_recommendations:
                st.markdown(f"""
                <div class="warning-box">
                    ⚠️ Only found {found_count} unique recommendations (requested {num_recommendations})
                </div>
                """, unsafe_allow_html=True)
            
            # Display recommendations in two columns
            cols = st.columns(2)
            for i, (_, row) in enumerate(recommendations.iterrows()):
                with cols[i % 2]:
                    with st.container():
                        st.markdown(f"""
                        <div class="recommendation-card">
                            <h3>#{i+1}: {row['track_name']}</h3>
                            <p><i>{row['artist_name']}</i></p>
                            <p class="similarity-score">Similarity: {row['similarity']:.2f}</p>
                            <a href="{recommender.get_spotify_link(row['track_name'], row['artist_name'])}" 
                               target="_blank" 
                               style="text-decoration: none;">
                                <button class="spotify-button">
                                    <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" fill="currentColor" viewBox="0 0 16 16">
                                        <path d="M8 0a8 8 0 1 0 0 16A8 8 0 0 0 8 0zm3.669 11.538a.498.498 0 0 1-.686.165c-1.879-1.147-4.243-1.407-7.028-.77a.499.499 0 0 1-.222-.973c3.048-.696 5.662-.397 7.77.892a.5.5 0 0 1 .166.686zm.979-2.178a.624.624 0 0 1-.858.205c-2.15-1.321-5.428-1.704-7.972-.932a.625.625 0 0 1-.362-1.194c2.905-.881 6.517-.454 8.986 1.063a.624.624 0 0 1 .206.858zm.084-2.268C10.154 5.56 5.9 5.419 3.438 6.166a.748.748 0 1 1-.434-1.432c2.825-.857 7.523-.692 10.492 1.07a.747.747 0 1 1-.764 1.288z"/>
                                    </svg>
                                    Play on Spotify
                                </button>
                            </a>
                        </div>
                        """, unsafe_allow_html=True)
            
        else:
            st.error("❌ Song not found in database. Please try another song.")

# Add footer
st.markdown(f"""
<div class="footer">
    <p style='color: {'rgba(255, 255, 255, 0.6)' if dark_mode else 'rgba(0, 0, 0, 0.6)'}; font-size: 0.9em;'>
    Music recommendation system powered by advanced audio feature analysis
    </p>
</div>
""", unsafe_allow_html=True)