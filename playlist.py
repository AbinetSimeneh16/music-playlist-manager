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
        temporary=self.head
        while temporary is not None:
            if temporary.song.song_id==song.song_id:
                print("Duplicate song ID.song  not added.")
                return
            temporary=temporary.next
        newnode=Node(song)
        if self.head is None:
            self.head=newnode
            self.tail=newnode
            self.current=newnode
        else:
            self.tail.next=newnode
            self.tail=newnode
    def display_playlist(self):
        temporary=self.head
        if temporary is None:
            print("The playlist is empty")
            return
        while temporary is not None:
            print(temporary.song.title, temporary.song.artist)
            temporary=temporary.next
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
        temporary=self.head
        previous=None
        while temporary is not None:
            if temporary.song.song_id==song_id:
                break
            previous=temporary
            temporary=temporary.next
        if temporary is None:
            return None
        successor = temporary.next
        removed_song = temporary.song
        if previous is None:
            self.head=temporary.next
        else:
            previous.next=temporary.next
        if temporary==self.tail:
            self.tail=previous
        if self.head is None:
            self.tail=None
            self.current=None
            return removed_song
        if self.current == temporary:
            if successor is not None:
                self.current = successor
            else:
                self.current = previous
        return removed_song
    def search_song(self,keyword):
        resultshead=None
        resultstail=None
        temporary=self.head
        while temporary is not None:
            if(keyword.lower() in temporary.song.title.lower()or keyword.lower() in temporary.song.artist.lower()):
                newnode=Node(temporary.song)
                if resultshead is None:
                    resultshead=newnode
                    resultstail=newnode
                else:
                    resultstail.next=newnode
                    resultstail=newnode
            temporary=temporary.next
        return resultshead
    def total_duration(self):
        total=0
        temporary=self.head
        while temporary is not None:
            total+=temporary.song.duration
            temporary=temporary.next
        return total
    def reverse_playlist(self):
        if self.head is None or self.head.next is None:
            return
        oldhead=self.head
        previous=None
        current=self.head
        nextnode=None
        while current is not None:
            nextnode=current.next
            current.next=previous
            previous=current
            current=nextnode
        self.head=previous
        self.tail=oldhead
    def insert_song(self,p,song):
        if p<0:
            print("invalid position")
            return
        temporary=self.head
        while temporary is not None:
            if temporary.song.song_id==song.song_id:
                print("Duplicate song ID. song not inserted.")
                return
            temporary=temporary.next
        newnode=Node(song)
        if self.head is None:
            if p !=0:
                print("invalid position!")
                return
            self.head=newnode
            self.tail=newnode
            self.current=newnode
            return
        if p==0:
            newnode.next=self.head
            self.head=newnode
            return
        temporary=self.head
        n=0
        while n<p-1 and temporary is not None:
            temporary=temporary.next
            n+=1
        if temporary is None:
            print("Invalid position")
            return
        newnode.next=temporary.next
        temporary.next=newnode
        if temporary==self.tail:
            self.tail=newnode
class DoublyNode:
    def __init__(self,song):
        self.song=song
        self.next=None
        self.prev=None
class DoublyPlaylist:
    def __init__(self):
        self.head=None
        self.tail=None
        self.current=None
    def add_song(self,song):
        temporary=self.head
        while temporary is not None:
            if temporary.song.song_id==song.song_id:
                print("Duplicate song id. song is not added")
                return
            temporary=temporary.next
        newnode=DoublyNode(song)
        if self.head is None:
            self.head=newnode
            self.tail=newnode
            self.current=newnode
        else:
            self.tail.next=newnode
            newnode.prev=self.tail
            self.tail=newnode
    
    def previous_song(self):
        if self.current is None:
            return None
        if self.current.prev is None:
            return None
        self.current=self.current.prev
        return self.current.song
    def next_song(self):
        if self.current is None:
            return None
        if self.current.next is None:
            return None
        self.current=self.current.next
        return self.current.song
    def current_song(self):
        if self.current is None:
            return None
        return self.current.song
    def display_playlist(self):
        temporary=self.head
        if temporary is None:
            print("The playlist is empty")
            return
        while temporary is not None:
            print(temporary.song.title, temporary.song.artist)
            temporary=temporary.next
    def total_duration(self):
        total=0
        temporary=self.head
        while temporary is not None:
            total+=temporary.song.duration
            temporary=temporary.next
        return total
    def reverse_playlist(self):
        if self.head is None or self.head.next is None:
            return
        temporary=self.head
        while temporary is not None:
            temporary.next,temporary.prev=temporary.prev,temporary.next
            temporary=temporary.prev
        self.head, self.tail=self.tail,self.head
    def remove_song(self,song_id):
        temporary=self.head
        while temporary is not None:
            if temporary.song.song_id==song_id:
                break
            temporary=temporary.next
        if temporary is None:
            return None
        successor=temporary.next
        predecessor=temporary.prev
        removed_song=temporary.song
        if temporary.prev is None:
            self.head=temporary.next
        else:
            temporary.prev.next=temporary.next
        if temporary.next is None:
            self.tail=temporary.prev
        else:
            temporary.next.prev=temporary.prev
        if self.head is None:
            self.tail=None
            self.current=None
            return removed_song
        if self.current==temporary:
            if successor is not None:
                self.current=successor
            else:
                self.current=predecessor
        return removed_song
    def insert_song(self,p,song):
        if p<0:
            print("Invalid position")
            return
        temporary=self.head
        while temporary is not None:
            if temporary.song.song_id==song.song_id:
                print("Duplicate song ID. Song not inserted")
                return
            temporary=temporary.next
        newnode=DoublyNode(song)
        if self.head is None:
            if p!=0:
                print("invalid position")
                return
            self.head=newnode
            self.tail=newnode
            self.current=newnode
            return
        if p==0:
            newnode.next=self.head
            self.head.prev=newnode
            self.head=newnode
            return
        temporary=self.head
        n=0
        while n<p-1 and temporary is not None:
            temporary=temporary.next
            n+=1
        if temporary is None:
            print("Invalid position")
            return
        newnode.next=temporary.next
        newnode.prev=temporary
        if temporary.next is not None:
            temporary.next.prev=newnode
        else:
            self.tail=newnode
        temporary.next=newnode
    def search_song(self,title):
        resultshead=None
        resultstail=None
        temporary=self.head
        while temporary is not None:
            if title.lower() in temporary.song.title.lower():
                newnode=DoublyNode(temporary.song)
                if resultshead is None:
                    resultshead=newnode
                    resultstail=newnode
                else:
                    resultstail.next=newnode
                    newnode.prev=resultstail
                    resultstail=newnode
            temporary=temporary.next
        return resultshead
class CircularNode:
    def __init__(self,song):
        self.song=song
        self.next=None
class CircularPlaylist:
    def __init__(self):
        self.head=None
        self.tail=None
        self.current=None
    def add_song(self,song):
        temporary=self.head
        if temporary is not None:
            while True:
                if temporary.song.song_id==song.song_id:
                    print("Duplicate song ID.Song is not added")
                    return
                temporary=temporary.next
                if temporary==self.head:
                    break
        new_node=CircularNode(song)
        if self.head is None:
            self.head=new_node
            self.tail=new_node
            self.current=new_node
            new_node.next=new_node
        else:
            self.tail.next=new_node
            self.tail=new_node
            self.tail.next=self.head
    def current_song(self):
        if self.current is None:
            return None
        return self.current.song
    def next_song(self):
        if self.current is None:
            return None
        self.current=self.current.next
        return self.current.song
    def display_playlist(self):
        temporary=self.head
        if temporary is None:
            print("The playlist is empty")
            return
        while True:
            print(temporary.song.title, temporary.song.artist)
            temporary=temporary.next
            if temporary==self.head:
                break
    def total_duration(self):
        total=0
        temporary=self.head
        if temporary is None:
            return 0
        while True:
            total+=temporary.song.duration
            temporary=temporary.next
            if temporary==self.head:
                break
        return total
    def remove_song(self,song_id):
        temporary=self.head
        previous=None
        if self.head is None:
            return
        found=False
        while True:
            if temporary.song.song_id==song_id:
                found=True
                break
            previous=temporary
            temporary=temporary.next
            if temporary==self.head:
                break
        if not found:
            return None
        if temporary is None:
            return None
        successor = temporary.next
        removed_song = temporary.song
        if temporary==self.head and temporary==self.tail:
            self.head=None
            self.tail=None
            self.current=None
            return removed_song
        if previous is None:
            self.head=temporary.next
            self.tail.next=self.head
        else:
            previous.next=temporary.next
        if temporary==self.tail:
            self.tail=previous
            self.tail.next=self.head
        if self.head is None:
            self.tail=None
            self.current=None
            return removed_song
        if self.current == temporary:
            self.current=successor
        return removed_song
    def search_song(self,keyword):
        results_head=None
        results_tail=None
        temporary=self.head
        if temporary is None:
            print("The playlist is empty")
            return
        while True:
            if(keyword.lower() in temporary.song.title.lower()or keyword.lower() in temporary.song.artist.lower() or keyword.lower() in temporary.song.album.lower()):
                newnode=CircularNode(temporary.song)
                if results_head is None:
                    results_head=newnode
                    results_tail=newnode
                else:
                    results_tail.next=newnode
                    results_tail=newnode
            temporary=temporary.next
            if temporary==self.head:
                break
        if results_head is not None:
            results_tail.next=results_head
        return results_head
    def insert_song(self,p,song):
        if p<0:
            print("Invalid position")
            return
        t=self.head
        if t is not None:
            while True:
                if t.song.song_id==song.song_id:
                    print("Duplicate song ID. Song is not inserted")
                    return
                t=t.next
                if t==self.head:
                    break
        newnode=CircularNode(song)

        if self.head is None:
            if p!=0:
                print("invalid position")
                return
            self.head=newnode
            self.tail=newnode
            self.current=newnode
            newnode.next=newnode
            return
        if p==0:
            newnode.next=self.head
            self.head=newnode
            self.tail.next=self.head
            return
        t=self.head
        i=0
        while i<p - 1 and t !=self.tail:
            t=t.next
            i+=1
        if i!=p - 1:
            print("invalid position")
            return
        newnode.next=t.next
        t.next=newnode

        if t==self.tail:
            self.tail=newnode
    def reverse_playlist(self):
        if self.head is None or self.head==self.tail:
            return
        previous=self.tail
        current=self.head
        next_node=None
        while current!=self.tail:
            next_node=current.next
            current.next=previous
            previous=current
            current=next_node
        current.next=previous
        self.tail=self.head
        self.head=current
    

            
