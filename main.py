from playlist import Song, Playlist,DoublyPlaylist,CircularPlaylist
print("\nTesting invalid song durations:")

try:
    Song(1, "A", "Artist", "Album", 0)
    assert False
except ValueError:
    print("Zero duration rejected!")

try:
    Song(2, "B", "Artist", "Album", -10)
    assert False
except ValueError:
    print("Negative duration rejected!")

try:
    Song(3, "C", "Artist", "Album", 2.5)
    assert False
except ValueError:
    print("Float duration rejected!")

try:
    Song(4, "D", "Artist", "Album", "100")
    assert False
except ValueError:
    print("String duration rejected!")

try:
    Song(5, "E", "Artist", "Album", True)
    assert False
except ValueError:
    print("Boolean duration rejected!")

print("Duration validation passed!")
print("\nMUSIC PLAYLIST TESTS")

print("1. Singly Linked List")
print("2. Doubly Linked List")
print("3. Circular Linked List")
print("4. Exit")

choice = input("\nEnter your choice(from number 1 to 4): ")
x=True
while x:

    if choice == "1":
        print("\nRunning Singly Linked List Tests...")
        print("\n Testing add song function in single linked list")

        playlist = Playlist()

        song1 = Song(1, "Happy", "NF", "HOPE", 263)
        song2 = Song(2, "Believer", "Imagine Dragons", "Evolve", 204)
        song3 = Song(3, "motto", "NF", "Fear", 200)

        playlist.add_song(song1)
        playlist.add_song(song2)
        playlist.add_song(song3)

        print(playlist.head.song.title)
        print(playlist.head.next.song.title)
        print("\nAdding duplicated song")
        song4 = Song(1, "Happy", "NF", "HOPE", 263)
        playlist.add_song(song4)

        print("\nDisplaying playlist:")
        playlist.display_playlist()
        print("\n displaying current song")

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
        next_track=playlist.next_song()
        if next_track is None:
            print("No next song available")
        print("\n Testing whether that current song remains Motto")
        print(playlist.current_song().title)

        print("\n Testing removing a middle song in single linked list")
        removed=playlist.remove_song(2)
        if removed is not None:
            print("Removed:", removed.title)
        else:
            print("song is not found")
        print("remaining songs")
        playlist.display_playlist()
        print("\n checking to remove a non existent song")
        removed=playlist.remove_song(99)
        print(removed)
        print("\n Testing the search song using single linked list")
        results=playlist.search_song("NF")
        if results is None:
            print("No matching songs found")
        else:
            while results is not None:
                print(results.song.title,"-",results.song.artist)
                results=results.next
        print("\n Testing partial matching")
        results=playlist.search_song("mo")
        print(results.song.title,"-",results.song.artist)
        print("\n searching for a keyword that doesn't exist")
        results=playlist.search_song("Teddy Afro")
        if results is None:
            print("No matching songs found")
        else:
            while results is not None:
                print(results.song.title,"-",results.song.artist)
                results=results.next
        print("\n Testing total duration")
        total=playlist.total_duration()
        print("total duration:",total,"seconds")
        print("\n Testing the duration of an empty playlist")
        empty_playlist=Playlist()
        print(empty_playlist.total_duration())
        print("\n Testing reverse playlist using single linked list")
        playlist.reverse_playlist()
        playlist.display_playlist()
        print("\n reversing an empty playlist")
        empty_playlist=Playlist()
        empty_playlist.reverse_playlist()
        print(empty_playlist.head)
        print(empty_playlist.tail)
        print("\n Testing insert song in single linked lists")
        insert_test=Playlist()
        song1=Song(4,"Tenanekegn","Teddy Afro","Tikur sew",240)
        song2=Song(5,"Sayat","Tamrat Desta","Kanchi Aybeltm",300)
        song3=Song(1, "Happy", "NF", "HOPE", 263)
        song4=Song(2, "Believer", "Imagine Dragons", "Evolve", 204)
        song5=Song(3, "motto", "NF", "Fear", 200)
        insert_test.add_song(song3)
        insert_test.add_song(song4)
        insert_test.add_song(song5)
        insert_test.insert_song(0,song2)
        insert_test.insert_song(1,song1)
        insert_test.display_playlist()
        print("\n Testing insert song by entering negative postion")
        song6=Song(6, "paralyzed", "NF", "Hope", 200)
        insert_test.insert_song(-1,song6)
        print("\n Testing insert song by entering invalid postion")
        insert_test.insert_song(100,song6)
        print("\n Testing insert song by entering duplicate id")
        song6=Song(1, "paralyzed", "NF", "Hope", 200)
        insert_test.insert_song(0,song6)
        print("\nTesting current song preservation:")

        test = Playlist()

        test.add_song(Song(1, "A", "Artist", "Album", 100))
        assert test.current.song.song_id == 1

        test.add_song(Song(2, "B", "Artist", "Album", 200))
        test.add_song(Song(3, "C", "Artist", "Album", 300))

        assert test.current.song.song_id == 1

        test.current = test.head.next

        test.reverse_playlist()

        assert test.current.song.song_id == 2

        print("Singly linked list passed!")

        print("\nTesting current song deletion:")

        test = Playlist()

        test.add_song(Song(1, "A", "Artist", "Album", 100))
        test.add_song(Song(2, "B", "Artist", "Album", 200))
        test.add_song(Song(3, "C", "Artist", "Album", 300))
        test.current = test.head.next

        test.remove_song(2)

        assert test.current.song.song_id == 3

        test.current = test.tail

        test.remove_song(3)

        assert test.current.song.song_id == 1

        print("Singly linked list passed!")
        print("\nadding one song, reversing it, and deleting it:")

        test = Playlist()

        test.add_song(Song(1, "A", "Artist", "Album", 100))

        assert test.head == test.tail
        assert test.current == test.head
        assert test.head.next is None

        test.reverse_playlist()

        assert test.head == test.tail
        assert test.current == test.head

        test.remove_song(1)

        assert test.head is None
        assert test.tail is None
        assert test.current is None

        print("Singly linked list passed!")
        print("\nTesting empty singly linked list:")

        test = Playlist()

        assert test.head is None
        assert test.tail is None
        assert test.current is None

        assert test.current_song() is None
        assert test.next_song() is None
        assert test.remove_song(1) is None
        assert test.search_song("A") is None
        assert test.total_duration() == 0

        test.reverse_playlist()
        test.display_playlist()

        assert test.head is None
        assert test.tail is None
        assert test.current is None

        print("Singly linked list passed!")
        choice = input("\nEnter your choice(from number 1 to 4): ")
        if choice=="4":
            x=False

        

    elif choice == "2":
        print("\nRunning Doubly Linked List Tests...")
        print("\nTesting doubly linked list")
        doubly_test=DoublyPlaylist()
        song1=Song(1,"Tenanekegn","Teddy Afro","Tikur sew",240)
        song2=Song(2,"Sayat","Tamrat Desta","Kanchi Aybeltm",300)
        doubly_test.add_song(song1)
        doubly_test.add_song(song2)
        print("Head:",doubly_test.head.song.title)
        print("Tail:",doubly_test.tail.song.title)
        print("Forward connection")
        print(doubly_test.head.next.song.title)
        print("Backward Connection")
        print(doubly_test.tail.prev.song.title)
        print("\n Testing previous_song:")
        doubly_test.current=doubly_test.tail
        previous=doubly_test.previous_song()
        if previous is not None:
            print("Now playing:",previous.title,"-",previous.artist)
        else:
            print("No previous song available")
        print("\n Testing boundary conditions")
        previous=doubly_test.previous_song()
        if previous is None:
            print("No previous song available")
        print("To check that the current song hasn't changed:")
        print(doubly_test.current.song.title)
        print("\n Testing DoublyPlaylist next_song:")
        doubly_test.current=doubly_test.head
        next_track=doubly_test.next_song()
        if next_track is not None:
            print("Now playing:",next_track.title,"-",next_track.artist)
        else:
            print("No next song available")
        print("\n Testing the boundary condition")
        next_track=doubly_test.next_song()
        if next_track is None:
            print("No next song available")
        print("To check that the current song remains unchanged")
        print(doubly_test.current.song.title)
        print("\n Testing current_song:")
        current=doubly_test.current_song()
        if current is not None:
            print("Currently playing:", current.title,"-",current.artist)
        else:
            print("playlist is empty")
        print("\n Testing display playlist:")
        doubly_test.display_playlist()
        print("\n Testing total_duration")
        print("Total duration:",doubly_test.total_duration(),"seconds")
        print("\n Before reversing")
        doubly_test.display_playlist()
        doubly_test.reverse_playlist()
        print("\n After reversing:")
        doubly_test.display_playlist()
        print("\n Testing removing a song:")
        print("\n removing a middle song")
        print("\n Befote removing:")
        doubly_test.display_playlist()
        removed=doubly_test.remove_song(2)
        if removed is not None:
            print("Removed:",removed.title)
        print("\n After removing")
        doubly_test.display_playlist()
        print("Removing a song that does not exist")
        result=doubly_test.remove_song(100)
        print(result)
        print("\nesting insert song in double linked list:")
        insert_test=DoublyPlaylist()
        insert_test.add_song(Song(1,"perfect","Ed Sheeran","Divide",263))
        insert_test.add_song(Song(2,"Believer","Imagine Dragons","Evolve",204))
        insert_test.add_song(Song(3,"photograph","Ed Sheeran","X",240))
        insert_test.insert_song(0,Song(4,"Shape of you","Ed Sheeran","Divide",233))
        insert_test.insert_song(2,Song(5,"Thunder","Imagine Dragons","Evolve",187))
        insert_test.insert_song(5,Song(6,"Failed","Alan Walker","Different world",212))
        print("\n After insertion:")
        insert_test.display_playlist()
        print("\n Testing search_song:")
        results=insert_test.search_song("Thunder")
        if results is None:
            print("No matching songs found")
        else:
            temporary=results
            while temporary is not None:
                print(temporary.song.title,"-",temporary.song.artist)
                temporary=temporary.next
        print("\n Testing a case sensitive search")
        results=insert_test.search_song("THUNDER")
        print(results.song.title,"-",results.song.artist)
        print("\n Testing a search with no matches")
        results=insert_test.search_song("Love")
        print(results)
        print("\nTesting current song preservation:")

        test = DoublyPlaylist()

        test.add_song(Song(1, "A", "Artist", "Album", 100))
        assert test.current.song.song_id == 1

        test.add_song(Song(2, "B", "Artist", "Album", 200))
        test.add_song(Song(3, "C", "Artist", "Album", 300))

        assert test.current.song.song_id == 1

        test.current = test.head.next

        test.reverse_playlist()

        assert test.current.song.song_id == 2

        print("Doubly linked list passed!")
        print("\nTesting current song deletion:")

        test = DoublyPlaylist()

        test.add_song(Song(1, "A", "Artist", "Album", 100))
        test.add_song(Song(2, "B", "Artist", "Album", 200))
        test.add_song(Song(3, "C", "Artist", "Album", 300))

        test.current = test.head.next

        test.remove_song(2)

        assert test.current.song.song_id == 3

        test.current = test.tail

        test.remove_song(3)

        assert test.current.song.song_id == 1

        print("Doubly linked list passed!")
        print("\nadding one song, reversing it, and deleting it:")

        test = DoublyPlaylist()

        test.add_song(Song(1, "A", "Artist", "Album", 100))

        assert test.head == test.tail
        assert test.current == test.head
        assert test.head.next is None
        assert test.head.prev is None

        test.reverse_playlist()

        assert test.head == test.tail
        assert test.current == test.head

        test.remove_song(1)

        assert test.head is None
        assert test.tail is None
        assert test.current is None

        print("Doubly linked list passed!")

        print("\nTesting empty doubly linked list:")

        test = DoublyPlaylist()

        assert test.head is None
        assert test.tail is None
        assert test.current is None

        assert test.current_song() is None
        assert test.next_song() is None
        assert test.previous_song() is None
        assert test.remove_song(1) is None
        assert test.search_song("A") is None
        assert test.total_duration() == 0

        test.reverse_playlist()
        test.display_playlist()

        assert test.head is None
        assert test.tail is None
        assert test.current is None

        print("Doubly linked list passed!")
        choice = input("\nEnter your choice(from number 1 to 4): ")
        if choice=="4":
            x=False


    elif choice == "3":
        print("\nRunning Circular Linked List Tests...")
        print("\n Testing Circular linked ist")
        circular_test=CircularPlaylist()
        circular_test.add_song(Song(1,"Happy","NF","Hope",200))
        circular_test.add_song(Song(2,"Romeo","Taylor","Ophilia",100))
        circular_test.add_song(Song(3,"Merkeb","Teddy","Das Tal",240))
        print(circular_test.head.song.title)
        print(circular_test.tail.song.title)
        print(circular_test.tail.next.song.title)
        print("\n Single node case")
        single=CircularPlaylist()
        single.add_song(Song(4,"Faded","Alan walker","Different world",212))
        print(single.head==single.tail)
        print(single.head.next==single.head)
        print("\n Testing current_song")
        current=circular_test.current_song()
        print(current.title,current.artist)

        print("\n Testing next_song:")
        next_track=circular_test.next_song()
        print(next_track.title,next_track.artist)
        print("\n Testing circular navigation")
        circular_test.current=circular_test.tail
        next_track=circular_test.next_song()
        print(next_track.title,next_track.artist)
        print("\n Testing display_playlist:")
        circular_test.display_playlist()
        print("\nTesting total_duration:")
        print(circular_test.total_duration())
        print("\n Testing removing a song")
        remove_test=CircularPlaylist()
        remove_test.add_song(Song(1,"Happy","NF","Hope",200))
        remove_test.add_song(Song(2,"Romeo","Taylor","Ophilia",100))
        remove_test.add_song(Song(3,"Merkeb","Teddy","Das Tal",240))
        print("\n Trying removing a middle song")
        removed=remove_test.remove_song(2)
        print(removed.title)
        remove_test.display_playlist()
        print("Try to remove the head:")
        removed=remove_test.remove_song(1)
        print(removed.title)
        remove_test.display_playlist()
        print("\n try removing the tail")
        removed=remove_test.remove_song(3)
        print(removed.title)
        print("\n removing a non-existent song")
        print(remove_test.remove_song(100))
        print("\n Testing search song in circular linked list")
        search_test = CircularPlaylist()

        search_test.add_song(Song(1, "Perfect", "Ed Sheeran", "Divide", 263))
        search_test.add_song(Song(2, "Believer", "Imagine Dragons", "Evolve", 204))
        search_test.add_song(Song(3, "Photograph", "Ed Sheeran", "Divide", 240))
        search_test.add_song(Song(4, "Faded", "Alan Walker", "Different World", 212))
        print("\nSearching by title:")
        results = search_test.search_song("perfect")

        if results is not None:
            temp = results
            while True:
                print(temp.song.title, "-", temp.song.artist)
                temp = temp.next
                if temp == results:
                    break

        print("\n Testing insering songs in the playlist using circular linked list")
        insert_test = CircularPlaylist()

        insert_test.add_song(Song(1, "Perfect", "Ed Sheeran", "Divide", 263))
        insert_test.add_song(Song(2, "Believer", "Imagine Dragons", "Evolve", 204))
        insert_test.add_song(Song(3, "Photograph", "Ed Sheeran", "X", 240))

        insert_test.insert_song(0, Song(4, "Faded", "Alan Walker", "Different World", 212))

        insert_test.insert_song(2, Song(5, "Thunder", "Imagine Dragons", "Evolve", 187))

        insert_test.insert_song(5, Song(6, "Shape of You", "Ed Sheeran", "Divide", 233))
        print("\nAfter insertions:")
        insert_test.display_playlist()

        print("Testing reverse playlist in circular linked list")
        reverse_test = CircularPlaylist()

        reverse_test.add_song(Song(1, "Perfect", "Ed Sheeran", "Divide", 263))
        reverse_test.add_song(Song(2, "Believer", "Imagine Dragons", "Evolve", 204))
        reverse_test.add_song(Song(3, "Photograph", "Ed Sheeran", "X", 240))

        print("\nBefore reversing:")
        reverse_test.display_playlist()

        reverse_test.reverse_playlist()

        print("\nAfter reversing:")
        reverse_test.display_playlist()

        print("\nTesting current song preservation:")

        test = CircularPlaylist()

        test.add_song(Song(1, "A", "Artist", "Album", 100))
        assert test.current.song.song_id == 1

        test.add_song(Song(2, "B", "Artist", "Album", 200))
        test.add_song(Song(3, "C", "Artist", "Album", 300))

        # Current should still be song 1.
        assert test.current.song.song_id == 1

        # Select song 2.
        test.current = test.head.next

        # Reverse the playlist.
        test.reverse_playlist()

        # Current should still be song 2.
        assert test.current.song.song_id == 2

        print("Circular linked list passed!")
        print("\nTesting current song deletion:")

        test = CircularPlaylist()

        test.add_song(Song(1, "A", "Artist", "Album", 100))
        test.add_song(Song(2, "B", "Artist", "Album", 200))
        test.add_song(Song(3, "C", "Artist", "Album", 300))

        test.current = test.head.next

        test.remove_song(2)

        assert test.current.song.song_id == 3

        test.current = test.tail

        test.remove_song(3)

        assert test.current.song.song_id == 1

        print("Circular linked list passed!")

        print("\nAdding one song, reversing it, and deleting it:")

        test = CircularPlaylist()

        test.add_song(Song(1, "A", "Artist", "Album", 100))

        assert test.head == test.tail
        assert test.current == test.head
        assert test.head.next == test.head

        test.reverse_playlist()

        assert test.head == test.tail
        assert test.current == test.head
        assert test.head.next == test.head

        test.remove_song(1)

        assert test.head is None
        assert test.tail is None
        assert test.current is None

        print("Circular linked list passed!")
        print("\nTesting empty circular linked list:")

        test = CircularPlaylist()

        assert test.head is None
        assert test.tail is None
        assert test.current is None

        assert test.current_song() is None
        assert test.next_song() is None
        assert test.remove_song(1) is None
        assert test.search_song("A") is None
        assert test.total_duration() == 0

        test.reverse_playlist()
        test.display_playlist()

        assert test.head is None
        assert test.tail is None
        assert test.current is None

        print("Circular linked list passed!")
        print("\nTesting circular traversal termination:")

        test = CircularPlaylist()

        test.add_song(Song(1, "A", "Artist", "Album", 100))
        test.add_song(Song(2, "B", "Artist", "Album", 200))
        test.add_song(Song(3, "C", "Artist", "Album", 300))

        temp = test.head
        count = 0

        while True:
            count += 1
            temp = temp.next

            if temp == test.head:
                break

        assert count == 3

        print("Circular traversal terminated correctly!")
        choice = input("\nEnter your choice(from number 1 to 4): ")
        if choice=="4":
            x=False
        

    elif choice == "4":
        print("Exiting program.")
        x=False
    else:
        print("Invalid choice!")



