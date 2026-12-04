from Backend.Utilities.formatting import cleanOutput
from mutagen.id3 import ID3, TIT2, TPE1, TPE2, TALB, TDRC, TRCK, TCON # For mp3 files
from mutagen.flac import FLAC # For flac files

def editMetadataMP3(songPath, choice):
    audio = ID3(songPath) # Creates an ID3 object for the mp3 file at the given song

    if "1" in choice: # If the user wants to edit the title
        print(f"Current audio file title is: {cleanOutput(audio.getall('TIT2'))}") # Shows current title
        newTitle = input("Enter the new title: ") # Takes in new title
        audio.setall('TIT2', [TIT2(encoding=3, text=newTitle)]) # Replaces the title with the new title   

    if "2" in choice: # If the user wants to edit the artist
        print(f"Current audio file artist is: {cleanOutput(audio.getall('TPE1'))}") # Shows current artist(s)
        newArtist = input("Enter the new artist: ") # Takes in new artist
        audio.setall('TPE1', [TPE1(encoding=3, text=newArtist)]) # Replaces the artist(s) with the new artist(s)

    if "3" in choice:
        print(f"Current audio file album is: {cleanOutput(audio.getall('TALB'))}") # Shows current album name
        newAlbum = input("Enter the new album: ") # Takes in new album name
        audio.setall('TALB', [TALB(encoding=3, text=newAlbum)]) # Replaces the album name with the new album name

    if "4" in choice:
        print(f"Current audio file album artist is: {cleanOutput(audio.getall('TPE2'))}") # Shows current album artist
        newAlbumArtist = input("Enter the new album artist: ") # Takes in new album artist
        audio.setall('TPE2', [TPE2(encoding=3, text=newAlbumArtist)]) # Replaces the album artist with the new album artist

    if "5" in choice:
        print(f"Current audio file album date is: {cleanOutput(audio.getall('TDRC'))}") # Shows current album date
        newAlbumDate = input("Enter the new album date: ") # Takes in new album date
        audio.setall('TDRC', [TDRC(encoding=3, text=newAlbumDate)]) # Replaces the album date with the new album date

    if "6" in choice:
        print(f"Current audio file track number is: {cleanOutput(audio.getall('TRCK'))}") # Shows current track number
        newTrackNumber = input("Enter the new track number: ") # Takes in new track number
        audio.setall('TRCK', [TRCK(encoding=3, text=newTrackNumber)]) # Replaces the track number with the new track number

    if "7" in choice:
        print(f"Current audio file genre is: {cleanOutput(audio.getall('TCON'))}") # Shows current genre
        newGenre = input("Enter the new genre: ") # Takes in new genre
        audio.setall('TCON', [TCON(encoding=3, text=newGenre)]) # Replaces the genre with the new genre

    audio.save() # Saves the changes to the audio file

def editMetadataFLAC(songPath, choice):
    audio = FLAC(songPath) # Creates an FLAC object for the flac file at the given song

    if "1" in choice: # If the user wants to edit the title
        print(f"Current audio file title is: {cleanOutput(audio.tags.get('TITLE'))}") # Shows current title
        newTitle = input("Enter the new title: ") # Takes in new title
        audio['TITLE'] = newTitle # Replaces the title with the new title

    if "2" in choice:
        print(f"Current audio file artist is: {cleanOutput(audio.tags.get('ARTIST'))}") # Shows current artist(s)
        newArtist = input("Enter the new artists (split with commas): ") # Takes in new artist

        newArtistList = [artist.strip() for artist in newArtist.split(",")] 
        # Splits the new artist(s) by commas and strips any whitespace,
        # necessary because FLAC files can have multiple artists instead of
        #  using a single string with a seperator like mp3

        audio['ARTIST'] = newArtistList # Replaces the artist(s) with the new artist(s)

    if "3" in choice:
        print(f"Current audio file album is: {cleanOutput(audio.tags.get('ALBUM'))}") # Shows current album name
        newAlbum = input("Enter the new album: ") # Takes in new album name
        audio['ALBUM'] = newAlbum # Replaces the album name with the new album name

    if "4" in choice:
        print(f"Current audio file album artist is: {cleanOutput(audio.tags.get('ALBUMARTIST'))}") # Shows current album artist
        newAlbumArtist = input("Enter the new album artist: ") # Takes in new album artist
        audio['ALBUMARTIST'] = newAlbumArtist # Replaces the album artist with the new album artist

    if "5" in choice:
        print(f"Current audio file album date is: {cleanOutput(audio.tags.get('DATE'))}") # Shows current album date
        newAlbumDate = input("Enter the new album date: ") # Takes in new album date
        audio['DATE'] = newAlbumDate # Replaces the album date with the new album date

    if "6" in choice:
        print(f"Current audio file track number is: {cleanOutput(audio.tags.get('TRACKNUMBER'))}") # Shows current track number
        newTrackNumber = input("Enter the new track number: ") # Takes in new track number
        audio['TRACKNUMBER'] = newTrackNumber # Replaces the track number with the new track number

    if "7" in choice:
        print(f"Current audio file genre is: {cleanOutput(audio.tags.get('GENRE'))}") # Shows current genre
        newGenre = input("Enter the new genre: ") # Takes in new genre
        audio['GENRE'] = newGenre # Replaces the genre with the new genre
    
    audio.save() # Saves the changes to the audio file