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

print("\n Testing Next_song")
next_track=playlist.next_song()
if next_track is not None:
    print("Now playing:", next_track.title,"-",next_track.artist)
else:
    print("No next song available")
print("\n Testing the boundary condition")
next_track=playlist.next_song()
if next_track is None:
    print("No next song available")
print("\n Testing whether that current song remains believer")
print(playlist.current_song().title)


