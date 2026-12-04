# Music Playlist Manager

## 1. Project Description

The Music Playlist Manager is a Python project that demonstrates how linked lists can be used to manage a music playlist.

The project implements three different linked-list data structures:

- Singly Linked List
- Doubly Linked List
- Circular Linked List

Each implementation supports playlist operations such as adding songs, removing songs, searching for songs, displaying the playlist, navigating between songs, reversing the playlist, and calculating the total duration.

## 2. Features

### Song Metadata

Each song contains the following information:

- Song ID
- Title
- Artist
- Album
- Duration

Song duration must be a positive integer, and duplicate song IDs are not allowed.

### Singly Linked List

- Add a song to the end of the playlist.
- Insert a song at a specified position.
- Display all songs.
- Navigate to the next song.
- Get the current song.
- Remove a song using its ID.
- Search for a song.
- Calculate the total playlist duration.
- Reverse the playlist.

### Doubly Linked List

Includes the singly linked list operations, with additional backward navigation.

- Navigate to the previous song.
- Navigate to the next song.
- Maintain both previous and next references between nodes.

### Circular Linked List

- Add and insert songs.
- Navigate continuously through the playlist.
- Automatically return to the first song after reaching the last song.
- Remove and search for songs.
- Calculate the total playlist duration.
- Reverse the playlist.

## 3. Project Structure

```text
Music_Playlist_manager/
│
├── playlist.py
├── main.py
└── README.md
```

- `playlist.py`: Contains the Song metadata model and the three linked-list implementations.
- `main.py`: Contains the runnable demonstration and manual test cases.
- `README.md`: Provides project information and execution instructions.

## 4. Requirements

- Python 3.x
- No external Python libraries are required.

## 5. How to Run the Project

### Step 1: Clone the Repository

```bash
git clone <https://github.com/AbinetSimeneh16/music-playlist-manager.git>
```

### Step 2: Navigate to the Project Directory

```bash
cd Music_Playlist_manager
```

### Step 3: Run the Program

```bash
python main.py
```

### Step 4: Select a Test Suite

The program provides a menu for selecting which implementation to test:

1. Singly Linked List
2. Doubly Linked List
3. Circular Linked List
4. Exit

Enter the corresponding number to run the selected test suite.

## 6. Testing

The project includes manual test cases for the three linked-list implementations.

The tests cover:

- Adding and inserting songs.
- Removing existing and nonexistent songs.
- Searching for songs.
- Navigating between songs.
- Reversing playlists.
- Calculating total playlist duration.
- Handling empty playlists.
- Handling playlists containing a single song.
- Preserving the current song after insertion and reversal.
- Handling deletion of the current song.
- Validating song duration and other input constraints.
- Ensuring circular traversal terminates correctly.


## 7. Conclusion

This project demonstrates the practical application of linked lists in managing a music playlist. By implementing singly, doubly, and circular linked lists, it highlights how different data structures affect navigation, memory usage, and playlist behavior.