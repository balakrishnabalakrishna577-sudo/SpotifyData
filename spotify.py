# Spotify Track Metadata Extraction and Visualization
import spotipy # Spotify API client library
import pandas as pd  # Data manipulation library
import matplotlib.pyplot as plt  # For visualizing data
from spotipy.oauth2 import SpotifyClientCredentials  # For Spotify API authentication
import re  # For regular expression operations

# Set up Spotify API credentials
sp = spotipy.Spotify(auth_manager=SpotifyClientCredentials(
    client_id='38c28b1be81b4e28901873cd20c4ad0e',  # Replace with your Spotify API client ID
    client_secret='7032e98a2b5c40738974ddda511f6c94'  # Replace with your Spotify API client secret
))

# Full track URL
track_url = "https://open.spotify.com/track/4PoWmEdKexRdtYImnUuWLv"

# Extract track ID from the URL
track_id = re.search(r'track/([a-zA-Z0-9]+)', track_url).group(1)

# Fetch track metadata using the Spotify API
track = sp.track(track_id)
print(track)

#Extract relevant metadata
track_data = {
    "Track Name": track['name'],
    "Artist": track['artists'][0]['name'],
    "Album": track['album']['name'],
    "Release Date": track['album']['release_date'],
    "Popularity": track.get('popularity', 0),
    "Duration (ms)": track.get('duration_ms', 0)/6000
}

# Display the extracted metadata
print(f"\nTrack Name: {track_data['Track Name']}")
print(f"Artist: {track_data['Artist']}")
print(f"Album: {track_data['Album']}")
print(f"Release Date: {track_data['Release Date']}")
print(f"Popularity: {track_data['Popularity']}")
print(f"Duration (min): {track_data['Duration (ms)']:.2f}")

# Convert metadata to DataFrame
df = pd.DataFrame([track_data])
print("\nTrack Metadata DataFrame:")
print(df)

# Save Metadata to CSV
df.to_csv('track_metadata.csv', index=False)

# Visualize track data
features = ['Popularity', 'Duration (ms)']
values = [track_data[feature] for feature in features]

plt.bar(features, values)
plt.title("Track Metadata")
plt.xlabel("Features")
plt.ylabel("Values")
plt.show()


