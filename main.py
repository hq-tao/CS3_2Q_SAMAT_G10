from Angeles import *
from Arellano import Playlist
from Molina import *

class Song:

    def __init__(self, title, artist, album, duration, language):
        self.title = title
        self.artist = artist
        self.album = album
        self.duration = duration
        self.language = language

    def __str__(self):
        return f"{self.title} - {self.artist}"

    def display_details(self):
        return (
            f"Title    : {self.title}\n"
            f"Artist   : {self.artist}\n"
            f"Album    : {self.album}\n"
            f"Duration : {self.duration}\n"
            f"Language : {self.language}"
        )

class Playlist:

    def __init__(self, name="My Playlist"):
        self.name = name
        self._songs = []

    def add(self, song):
        self._songs.append(song)

    def getByTitle(self, song_title):
        target = song_title.strip().lower()
        for song in self._songs:
            if song.title.lower() == target:
                return song
        return None

    def getAll(self):
        return self._songs

    def removeByTitle(self, song_title):
        target = song_title.strip().lower()
        for index, song in enumerate(self._songs):
            if song.title.lower() == target:
                del self._songs[index]
                return True
        return False

    def count(self):
        return len(self._songs)


def print_menu():
    print("\n=== Music Playlist Manager ===")
    print("1. Add song (add)")
    print("2. Get song by title (get)")
    print("3. Get all songs (get all)")
    print("4. Remove song by title (remove)")
    print("5. Count songs (count)")
    print("6. Exit")


def main():
    playlist = Playlist("Lab Playlist")

    while True:
        print_menu()
        choice = input("\nWhat would you like to do? ").strip().lower()

        if choice in ("1", "add"):
            title = input("Enter song title: ").strip()
            artist = input("Enter artist: ").strip()
            album = input("Enter album: ").strip()
            duration = input("Enter duration (e.g., 3:18): ").strip()
            language = input("Enter language: ").strip()

            song = Song(title, artist, album, duration, language)
            playlist.add(song)
            print(f"Added: {song}")

        elif choice in ("2", "get"):
            title = input("Enter song title to search: ").strip()
            found_song = playlist.getByTitle(title)
            if found_song:
                print("\n--- Song Found ---")
                print(found_song.display_details())
            else:
                print(f"No song found with title '{title}'.")

        elif choice in ("3", "get all", "getall"):
            songs = playlist.getAll()
            if not songs:
                print("The playlist is currently empty.")
            else:
                print(f"\n--- {playlist.name} ({playlist.count()} songs) ---")
                for song in songs:
                    print(song)

        elif choice in ("4", "remove", "removeby"):
            title = input("Enter song title to remove: ").strip()
            removed = playlist.removeByTitle(title)
            if removed:
                print(f"Removed song titled '{title}' from the playlist.")
            else:
                print(f"Could not remove: no song found with title '{title}'.")

        elif choice in ("5", "count"):
            print(f"Total songs in playlist: {playlist.count()}")

        elif choice in ("6", "exit", "quit"):
            print("Exiting playlist manager. Goodbye!")
            break

        else:
            print("Invalid option. Please choose add, get, get all, remove, count, or exit.")


if __name__ == "__main__":
    main()
           
