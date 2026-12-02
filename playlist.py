class Song:
    def __init__(self,song_id,title,artist,album,duration):
        if isinstance(duration,int):
            if isinstance(duration,bool):
                raise ValueError("Duration Must be a positive integer")
            elif duration <=0:
                raise ValueError("Duration Must be a positive integer")
        else:
            raise ValueError("Duration Must be a positive integer")   
        self.song_id=song_id
        self.title=title
        self.artist=artist
        self.album=album
        self.duration=duration
class Node:
    def __init__(self,song):
        self.song=song
        self.next=None
class Playlist:
    def __init__(self):
        self.head=None
        self.tail=None
        self.current=None
    def add_song(self,song):
        new_node=Node(song)
        if self.head is None:
            self.head=new_node
            self.tail=new_node
            self.current=new_node
        else:
            self.tail.next=new_node
            self.tail=new_node
    def display_playlist(self):
        temp=self.head
        if temp is None:
            print("The playlist is empty")
            return
        while temp is not None:
            print(temp.song.title, temp.song.artist)
            temp=temp.next
    def current_song(self):
        if self.current is None:
            return None
        else:
            return self.current.song
    def next_song(self):
        if self.current is None:
            return None
        if self.current.next is None:
            return None
        self.current=self.current.next
        return self.current.song