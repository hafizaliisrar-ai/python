class playlist:
    def __init__(self, name):
        self.name = name
        self.songs = []
        print(f"Playlist '{self.name}' created.")
    def add_song(self, song):
        self.songs.append(song)
        print(f"Song '{song}' added to playlist '{self.name}'.")
    def remove_song(self, song):
        if song in self.songs:
            self.songs.remove(song)
            print(f"Song '{song}' removed from playlist '{self.name}'.")
        else:
            print(f"Song '{song}' not found in playlist '{self.name}'.")
    def display_songs(self):
        print(f"\nSongs in playlist '{self.name}':")
        if len(self.songs) == 0:
            print("No songs in the playlist.")
        else:
            for song in self.songs:
                print(f"- {song}")
    def __del__(self):
        print(f"Playlist '{self.name}' deleted.")

P =playlist("My Favorite Songs")
while True:
    print("\nOptions:")
    print("1. Add a song")
    print("2. Remove a song")
    print("3. Display songs")
    print("4. Exit")
    choice = int(input("Enter your choice (1-4): "))
    
    if choice == 1:
        song_name = input("Enter the name of the song to add: ")
        P.add_song(song_name)
    elif choice == 2:
        song_name = input("Enter the name of the song to remove: ")
        P.remove_song(song_name)
    elif choice == 3:
        P.display_songs()
    elif choice == 4:
        del P
        break
    else:
        print("Invalid choice. Please try again.")
        
print("programFinished!")