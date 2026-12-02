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
    def remove_song(self,song_id):
        temp=self.head
        previous=None
        while temp is not None:
            if temp.song.song_id==song_id:
                break
            previous=temp
            temp=temp.next
        if temp is None:
            return None
        successor = temp.next
        removed_song = temp.song
        if previous is None:
            self.head=temp.next
        else:
            previous.next=temp.next
        if temp==self.tail:
            self.tail=previous
        if self.head is None:
            self.tail=None
            self.current=None
            return removed_song
        if self.current == temp:
            if successor is not None:
                self.current = successor
            else:
                self.current = previous
        return removed_song
    def search_song(self,keyword):
        results_head=None
        results_tail=None
        temp=self.head
        while temp is not None:
            if(keyword.lower() in temp.song.title.lower()or keyword.lower() in temp.song.artist.lower()):
                new_node=Node(temp.song)
                if results_head is None:
                    results_head=new_node
                    results_tail=new_node
                else:
                    results_tail.next=new_node
                    results_tail=new_node
            temp=temp.next
        return results_head