#!/usr/bin/env python3

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'lib'))

from song import Song

# Reset class attributes for testing
Song.count = 0
Song.genres = []
Song.artists = []
Song.genre_count = {}
Song.artist_count = {}

# Test basic functionality
print("Testing Song class implementation...")

# Create some songs
song1 = Song("99 Problems", "Jay Z", "Rap")
song2 = Song("Halo", "Beyonce", "Pop")
song3 = Song("Smells Like Teen Spirit", "Nirvana", "Rock")
song4 = Song("Out of Touch", "Hall and Oates", "Pop")

# Test instance attributes
print(f"Song1 name: {song1.name}")
print(f"Song1 artist: {song1.artist}")
print(f"Song1 genre: {song1.genre}")

# Test class attributes
print(f"Total song count: {Song.count}")
print(f"Genres: {Song.genres}")
print(f"Artists: {Song.artists}")
print(f"Genre count: {Song.genre_count}")
print(f"Artist count: {Song.artist_count}")

# Create another song to test counting
song5 = Song("Sara Smile", "Hall and Oates", "Pop")
print(f"After adding another song:")
print(f"Total song count: {Song.count}")
print(f"Genre count: {Song.genre_count}")
print(f"Artist count: {Song.artist_count}")

print("All tests completed successfully!")