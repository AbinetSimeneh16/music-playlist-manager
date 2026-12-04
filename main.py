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
        print("\n    demonstration Tests   ")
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
       
        print("\nSINGLY LINKED LIST ASSERTION TESTS ")

        test = Playlist()

        song1 = Song(1, "Imagine", "John Lennon", "Imagine", 180)
        song2 = Song(2, "Bohemian Rhapsody", "Queen", "A Night at the Opera", 300)
        song3 = Song(3, "Numb", "Linkin Park", "Meteora", 210)

        test.add_song(song1)
        test.add_song(song2)
        test.add_song(song3)

        assert test.head.song == song1
        assert test.tail.song == song3
        assert test.current.song == song1
        assert test.head.next.song == song2
        assert test.tail.next is None

        print("1. Adding songs and checking references: PASSED")


        duplicate = Song(1, "Another Song", "Another Artist", "Album", 200)

        old_tail = test.tail
        old_duration = test.total_duration()

        test.add_song(duplicate)

        assert test.tail == old_tail
        assert test.total_duration() == old_duration

        print("2. Duplicate song ID: PASSED")


        assert test.current_song() == song1

        print("3. Current song: PASSED")


        assert test.next_song() == song2
        assert test.next_song() == song3
        assert test.next_song() is None
        assert test.current.song == song3

        print("4. Next song and tail boundary: PASSED")


        search_result = test.search_song("B")

        assert search_result is not None
        assert search_result.song == song2

        print("5. Search for an existing song: PASSED")


        assert test.search_song("Nonexistent") is None

        print("6. Search for a nonexistent song: PASSED")


        assert test.total_duration() == 690

        print("7. Total duration: PASSED")


        song4 = Song(4, "Perfect", "Ed Sheeran", "Divide", 250)

        test.insert_song(0, song4)

        assert test.head.song == song4
        assert test.head.next.song == song1

        print("8. Insert at the beginning: PASSED")


        song5 = Song(5, "Yellow", "Coldplay", "Parachutes", 240)

        test.insert_song(2, song5)

        assert test.head.next.next.song == song5

        print("9. Insert in the middle: PASSED")

        song6 = Song(6, "Halo", "Beyonce", "I Am... Sasha Fierce", 220)

        test.insert_song(5, song6)

        assert test.tail.song == song6
        assert test.tail.next is None

        print("10. Insert at the end: PASSED")


        duplicate_insert = Song(2, "Different Song", "Different Artist", "Album", 150)

        old_tail = test.tail
        old_duration = test.total_duration()

        test.insert_song(2, duplicate_insert)

        assert test.tail == old_tail
        assert test.total_duration() == old_duration

        print("11. Duplicate ID during insertion: PASSED")


        old_head = test.head
        old_tail = test.tail
        old_duration = test.total_duration()

        test.insert_song(-1, Song(7, "Test A", "Artist A", "Album A", 100))
        test.insert_song(20, Song(8, "Test B", "Artist B", "Album B", 100))

        assert test.head == old_head
        assert test.tail == old_tail
        assert test.total_duration() == old_duration

        print("12. Invalid insertion positions: PASSED")


        test = Playlist()

        test.add_song(song1)
        test.add_song(song2)
        test.add_song(song3)

        test.next_song()
        selected_song = test.current

        test.insert_song(0, song4)

        assert test.current == selected_song
        assert test.current.song == song2

        print("13. Current song after insertion: PASSED")


        test = Playlist()

        test.add_song(song1)
        test.add_song(song2)
        test.add_song(song3)

        test.next_song()
        selected_song = test.current

        test.reverse_playlist()

        assert test.head.song == song3
        assert test.head.next.song == song2
        assert test.tail.song == song1
        assert test.tail.next is None
        assert test.current == selected_song
        assert test.current.song == song2

        print("14. Reverse playlist and preserve current song: PASSED")


        test = Playlist()

        test.add_song(song1)
        test.add_song(song2)
        test.add_song(song3)

        assert test.remove_song(1) == song1
        assert test.head.song == song2

        print("15. Remove the head: PASSED")


        
        assert test.remove_song(2) == song2
        assert test.head.song == song3
        assert test.tail.song == song3

        print("16. Remove a middle song: PASSED")


        
        test = Playlist()

        test.add_song(song1)
        test.add_song(song2)
        test.add_song(song3)

        assert test.remove_song(3) == song3
        assert test.tail.song == song2
        assert test.tail.next is None

        print("17. Remove the tail: PASSED")


        
        test = Playlist()

        test.add_song(song1)
        test.add_song(song2)
        test.add_song(song3)

        test.next_song()

        assert test.remove_song(2) == song2
        assert test.current.song == song3

        print("18. Remove current song with a successor: PASSED")


        test = Playlist()

        test.add_song(song1)
        test.add_song(song2)
        test.add_song(song3)

        test.next_song()
        test.next_song()

        assert test.remove_song(3) == song3
        assert test.current.song == song2
        assert test.tail.song == song2

        print("19. Remove current tail song: PASSED")


        test = Playlist()

        test.add_song(song1)
        test.add_song(song2)

        old_head = test.head
        old_tail = test.tail

        assert test.remove_song(100) is None
        assert test.head == old_head
        assert test.tail == old_tail

        print("20. Remove nonexistent song: PASSED")


        test = Playlist()

        test.add_song(song1)

        assert test.remove_song(1) == song1
        assert test.head is None
        assert test.tail is None
        assert test.current is None

        print("21. Remove the only song: PASSED")


        test = Playlist()

        assert test.current_song() is None
        assert test.next_song() is None
        assert test.search_song("Imagine") is None
        assert test.remove_song(1) is None
        assert test.total_duration() == 0

        test.reverse_playlist()

        assert test.head is None
        assert test.tail is None
        assert test.current is None

        print("22. Empty playlist: PASSED")


        test = Playlist()

        test.add_song(song1)

        assert test.head == test.tail
        assert test.tail == test.current
        assert test.current_song() == song1
        assert test.next_song() is None

        test.reverse_playlist()

        assert test.head == test.tail
        assert test.head.song == song1

        print("23. Single-song playlist: PASSED")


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
       
        print("\nDOUBLY LINKED LIST ASSERTION TESTS")

        test = DoublyPlaylist()

        song1 = Song(1, "Imagine", "John Lennon", "Imagine", 180)
        song2 = Song(2, "Bohemian Rhapsody", "Queen", "A Night at the Opera", 300)
        song3 = Song(3, "Numb", "Linkin Park", "Meteora", 210)

        test.add_song(song1)
        test.add_song(song2)
        test.add_song(song3)

        assert test.head.song == song1
        assert test.tail.song == song3
        assert test.current.song == song1
        assert test.head.prev is None
        assert test.head.next.song == song2
        assert test.head.next.prev == test.head
        assert test.tail.prev.song == song2
        assert test.tail.next is None

        print("1. Adding songs and checking references: PASSED")


        duplicate = Song(1, "Another Song", "Another Artist", "Album", 200)

        old_tail = test.tail
        old_duration = test.total_duration()

        test.add_song(duplicate)

        assert test.tail == old_tail
        assert test.total_duration() == old_duration

        print("2. Duplicate song ID: PASSED")


        assert test.current_song() == song1

        print("3. Current song: PASSED")


        assert test.next_song() == song2
        assert test.next_song() == song3

        print("4. Forward navigation: PASSED")


        assert test.next_song() is None
        assert test.current.song == song3

        print("5. Forward navigation boundary: PASSED")


        assert test.previous_song() == song2
        assert test.previous_song() == song1

        print("6. Backward navigation: PASSED")


        assert test.previous_song() is None
        assert test.current.song == song1

        print("7. Backward navigation boundary: PASSED")


        search_result = test.search_song("Bohemian")

        assert search_result is not None
        assert search_result.song == song2
        assert search_result.prev is None
        assert search_result.next is None

        print("8. Search for an existing song: PASSED")


        assert test.search_song("Nonexistent") is None

        print("9. Search for a nonexistent song: PASSED")


        assert test.total_duration() == 690

        print("10. Total duration: PASSED")


        song4 = Song(4, "Perfect", "Ed Sheeran", "Divide", 250)

        test.insert_song(0, song4)

        assert test.head.song == song4
        assert test.head.prev is None
        assert test.head.next.song == song1
        assert test.head.next.prev == test.head

        print("11. Insert at the beginning: PASSED")


        song5 = Song(5, "Yellow", "Coldplay", "Parachutes", 240)

        test.insert_song(2, song5)

        assert test.head.next.next.song == song5
        assert test.head.next.next.prev.song == song1
        assert test.head.next.next.next.prev.song == song5

        print("12. Insert in the middle: PASSED")


        song6 = Song(6, "Halo", "Beyonce", "I Am... Sasha Fierce", 220)

        test.insert_song(5, song6)

        assert test.tail.song == song6
        assert test.tail.prev.song == song3
        assert test.tail.next is None
        assert test.tail.prev.next == test.tail

        print("13. Insert at the end: PASSED")


        duplicate_insert = Song(2, "Different Song", "Different Artist", "Album", 150)

        old_tail = test.tail
        old_duration = test.total_duration()

        test.insert_song(2, duplicate_insert)

        assert test.tail == old_tail
        assert test.total_duration() == old_duration

        print("14. Duplicate ID during insertion: PASSED")


        old_head = test.head
        old_tail = test.tail
        old_duration = test.total_duration()

        test.insert_song(-1, Song(7, "Test A", "Artist A", "Album A", 100))
        test.insert_song(20, Song(8, "Test B", "Artist B", "Album B", 100))

        assert test.head == old_head
        assert test.tail == old_tail
        assert test.total_duration() == old_duration

        print("15. Invalid insertion positions: PASSED")


        test = DoublyPlaylist()

        test.add_song(song1)
        test.add_song(song2)
        test.add_song(song3)

        test.next_song()
        selected_song = test.current

        test.insert_song(0, song4)

        assert test.current == selected_song
        assert test.current.song == song2

        print("16. Current song after insertion: PASSED")


        test = DoublyPlaylist()

        test.add_song(song1)
        test.add_song(song2)
        test.add_song(song3)

        test.next_song()
        selected_song = test.current

        test.reverse_playlist()

        assert test.head.song == song3
        assert test.tail.song == song1
        assert test.head.prev is None
        assert test.tail.next is None

        assert test.head.next.song == song2
        assert test.head.next.prev == test.head
        assert test.head.next.next == test.tail
        assert test.tail.prev == test.head.next

        assert test.current == selected_song
        assert test.current.song == song2

        print("17. Reverse playlist and preserve current song: PASSED")


        test = DoublyPlaylist()

        test.add_song(song1)
        test.add_song(song2)
        test.add_song(song3)

        assert test.remove_song(1) == song1
        assert test.head.song == song2
        assert test.head.prev is None

        print("18. Remove the head: PASSED")


        assert test.remove_song(2) == song2
        assert test.head.song == song3
        assert test.head == test.tail
        assert test.head.prev is None
        assert test.head.next is None

        print("19. Remove a middle song: PASSED")


        test = DoublyPlaylist()

        test.add_song(song1)
        test.add_song(song2)
        test.add_song(song3)

        assert test.remove_song(3) == song3
        assert test.tail.song == song2
        assert test.tail.next is None
        assert test.tail.prev.song == song1

        print("20. Remove the tail: PASSED")


        test = DoublyPlaylist()

        test.add_song(song1)
        test.add_song(song2)
        test.add_song(song3)

        test.next_song()

        assert test.remove_song(2) == song2
        assert test.current.song == song3

        print("21. Remove current song with a successor: PASSED")


        test = DoublyPlaylist()

        test.add_song(song1)
        test.add_song(song2)
        test.add_song(song3)

        test.next_song()
        test.next_song()

        assert test.remove_song(3) == song3
        assert test.current.song == song2
        assert test.tail.song == song2

        print("22. Remove current tail song: PASSED")


        test = DoublyPlaylist()

        test.add_song(song1)
        test.add_song(song2)

        old_head = test.head
        old_tail = test.tail

        assert test.remove_song(100) is None
        assert test.head == old_head
        assert test.tail == old_tail

        print("23. Remove nonexistent song: PASSED")


        test = DoublyPlaylist()

        test.add_song(song1)

        assert test.remove_song(1) == song1
        assert test.head is None
        assert test.tail is None
        assert test.current is None

        print("24. Remove the only song: PASSED")


        test = DoublyPlaylist()

        assert test.current_song() is None
        assert test.next_song() is None
        assert test.previous_song() is None
        assert test.search_song("Imagine") is None
        assert test.remove_song(1) is None
        assert test.total_duration() == 0

        test.reverse_playlist()

        assert test.head is None
        assert test.tail is None
        assert test.current is None

        print("25. Empty playlist: PASSED")


        test = DoublyPlaylist()

        test.add_song(song1)

        assert test.head == test.tail
        assert test.tail == test.current
        assert test.head.prev is None
        assert test.head.next is None

        assert test.current_song() == song1
        assert test.next_song() is None
        assert test.previous_song() is None

        test.reverse_playlist()

        assert test.head == test.tail
        assert test.head.song == song1

        print("26. Single-song playlist: PASSED")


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

        
        print("\nCIRCULAR LINKED LIST ASSERTION TESTS")

        test = CircularPlaylist()

        song1 = Song(1, "Imagine", "John Lennon", "Imagine", 180)
        song2 = Song(2, "Bohemian Rhapsody", "Queen", "A Night at the Opera", 300)
        song3 = Song(3, "Numb", "Linkin Park", "Meteora", 210)

        test.add_song(song1)
        test.add_song(song2)
        test.add_song(song3)

        assert test.head.song == song1
        assert test.tail.song == song3
        assert test.current.song == song1
        assert test.tail.next == test.head
        assert test.head.next.song == song2
        assert test.head.next.next.song == song3

        print("1. Adding songs and checking circular references: PASSED")


        duplicate = Song(1, "Another Song", "Another Artist", "Album", 200)

        old_tail = test.tail
        old_duration = test.total_duration()

        test.add_song(duplicate)

        assert test.tail == old_tail
        assert test.total_duration() == old_duration

        print("2. Duplicate song ID: PASSED")


        assert test.current_song() == song1

        print("3. Current song: PASSED")


        assert test.next_song() == song2
        assert test.next_song() == song3

        print("4. Forward navigation: PASSED")


        assert test.next_song() == song1
        assert test.current == test.head

        print("5. Circular navigation: PASSED")


        search_result = test.search_song("Queen")

        assert search_result is not None
        assert search_result.song == song2
        assert search_result.next == search_result

        print("6. Search for an existing song: PASSED")


        search_result = test.search_song("o")

        assert search_result is not None
        assert search_result.song == song1
        assert search_result.next.song == song2
        assert search_result.next.next.song == song3
        assert search_result.next.next.next == search_result

        print("7. Search for multiple songs: PASSED")


        assert test.search_song("Nonexistent") is None

        print("8. Search for a nonexistent song: PASSED")


        assert test.total_duration() == 690

        print("9. Total duration: PASSED")

        song4 = Song(4, "Perfect", "Ed Sheeran", "Divide", 250)

        test.insert_song(0, song4)

        assert test.head.song == song4
        assert test.head.next.song == song1
        assert test.tail.next == test.head

        print("10. Insert at the beginning: PASSED")

        song5 = Song(5, "Yellow", "Coldplay", "Parachutes", 240)

        test.insert_song(2, song5)

        assert test.head.next.next.song == song5
        assert test.tail.next == test.head

        print("11. Insert in the middle: PASSED")


        song6 = Song(6, "Halo", "Beyonce", "I Am... Sasha Fierce", 220)

        test.insert_song(5, song6)

        assert test.tail.song == song6
        assert test.tail.next == test.head

        print("12. Insert at the end: PASSED")


        duplicate_insert = Song(2, "Different Song", "Different Artist", "Album", 150)

        old_tail = test.tail
        old_duration = test.total_duration()

        test.insert_song(2, duplicate_insert)

        assert test.tail == old_tail
        assert test.total_duration() == old_duration

        print("13. Duplicate ID during insertion: PASSED")


        old_head = test.head
        old_tail = test.tail
        old_duration = test.total_duration()

        test.insert_song(-1, Song(7, "Test A", "Artist A", "Album A", 100))
        test.insert_song(20, Song(8, "Test B", "Artist B", "Album B", 100))

        assert test.head == old_head
        assert test.tail == old_tail
        assert test.total_duration() == old_duration

        print("14. Invalid insertion positions: PASSED")


        test = CircularPlaylist()

        test.add_song(song1)
        test.add_song(song2)
        test.add_song(song3)

        test.next_song()
        selected_song = test.current

        test.insert_song(0, song4)

        assert test.current == selected_song
        assert test.current.song == song2

        print("15. Current song after insertion: PASSED")


        test = CircularPlaylist()

        test.add_song(song1)
        test.add_song(song2)
        test.add_song(song3)

        test.next_song()
        selected_song = test.current

        test.reverse_playlist()

        assert test.head.song == song3
        assert test.head.next.song == song2
        assert test.tail.song == song1
        assert test.tail.next == test.head
        assert test.current == selected_song
        assert test.current.song == song2

        print("16. Reverse playlist and preserve current song: PASSED")

        test = CircularPlaylist()

        test.add_song(song1)
        test.add_song(song2)
        test.add_song(song3)

        assert test.remove_song(1) == song1
        assert test.head.song == song2
        assert test.tail.next == test.head

        print("17. Remove the head: PASSED")


        test = CircularPlaylist()

        test.add_song(song1)
        test.add_song(song2)
        test.add_song(song3)

        assert test.remove_song(2) == song2
        assert test.head.song == song1
        assert test.head.next.song == song3
        assert test.tail.next == test.head

        print("18. Remove a middle song: PASSED")


        test = CircularPlaylist()

        test.add_song(song1)
        test.add_song(song2)
        test.add_song(song3)

        assert test.remove_song(3) == song3
        assert test.tail.song == song2
        assert test.tail.next == test.head

        print("19. Remove the tail: PASSED")

        test = CircularPlaylist()

        test.add_song(song1)
        test.add_song(song2)
        test.add_song(song3)

        test.next_song()

        assert test.remove_song(2) == song2
        assert test.current.song == song3

        print("20. Remove current song with a successor: PASSED")


        test = CircularPlaylist()

        test.add_song(song1)
        test.add_song(song2)
        test.add_song(song3)

        test.next_song()
        test.next_song()

        assert test.remove_song(3) == song3
        assert test.current.song == song1
        assert test.tail.song == song2
        assert test.tail.next == test.head

        print("21. Remove current tail song: PASSED")


        test = CircularPlaylist()

        test.add_song(song1)
        test.add_song(song2)

        old_head = test.head
        old_tail = test.tail

        assert test.remove_song(100) is None
        assert test.head == old_head
        assert test.tail == old_tail
        assert test.tail.next == test.head

        print("22. Remove nonexistent song: PASSED")


        test = CircularPlaylist()

        test.add_song(song1)

        assert test.remove_song(1) == song1
        assert test.head is None
        assert test.tail is None
        assert test.current is None

        print("23. Remove the only song: PASSED")


    
        test = CircularPlaylist()

        assert test.current_song() is None
        assert test.next_song() is None
        assert test.search_song("Imagine") is None
        assert test.remove_song(1) is None
        assert test.total_duration() == 0

        test.reverse_playlist()

        assert test.head is None
        assert test.tail is None
        assert test.current is None

        print("24. Empty playlist: PASSED")


        test = CircularPlaylist()

        test.add_song(song1)

        assert test.head == test.tail
        assert test.tail == test.current
        assert test.head.next == test.head

        assert test.current_song() == song1
        assert test.next_song() == song1

        test.reverse_playlist()

        assert test.head == test.tail
        assert test.head.next == test.head

        print("25. Single-song playlist: PASSED")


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
        choice = input("\nEnter your choice(from number 1 to 4): ")
        if choice=="4":
            x=False



