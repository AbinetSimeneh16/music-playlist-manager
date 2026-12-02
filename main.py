from playlist import Song, Playlist

playlist = Playlist()

song1 = Song(1, "Happy", "NF", "HOPE", 263)
song2 = Song(2, "Believer", "Imagine Dragons", "Evolve", 204)

playlist.add_song(song1)
playlist.add_song(song2)

print(playlist.head.song.title)
print(playlist.head.next.song.title)

print("\nDisplaying playlist:")
playlist.display_playlist()

current=playlist.current_song()
if current is not None:
    print("currently playing:", current.title,"-",current.artist)
else:
    print("No song is currently playing")


