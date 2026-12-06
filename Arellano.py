#Arellano, Joaquin Ethan D.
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
        target = Song_title.strip().lower()
        for index, song in enumerate(self._songs):
            if song.title.lower() == target:
                del self._songs[index]
                return True
        return False

    def count(self):
        return len(self._songs)
