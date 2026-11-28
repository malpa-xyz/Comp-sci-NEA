from Backend.Utilities.file_input import getSong
from Backend.Utilities.formatting import cleanOutput
from mutagen.id3 import ID3, TIT2, TPE1, TALB # For mp3 files
from mutagen.flac import FLAC # For flac files

def editMetadataMP3(choice):        
    audio = ID3(getSong()) # Sets audio to the mp3 file, calls getSong function to get the song path from the user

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
        
    audio.save() # Saves the changes to the audio file

def editMetadataFLAC(choice):
        audio = FLAC(getSong()) # Sets audio to the flac file, calls getSong function to get the song path from the user

        if "1" in choice: # If the user wants to edit the title
            print(f"Current audio file title is: {cleanOutput(audio.tags.get('TITLE'))}") # Shows current title
            newTitle = input("Enter the new title: ") # Takes in new title
            audio['TITLE'] = newTitle # Replaces the title with the new title

        if "2" in choice:
            print(f"Current audio file artist is: {cleanOutput(audio.tags.get('ARTIST'))}") # Shows current artist(s)
            newArtist = input("Enter the new artist: ") # Takes in new artist
            audio['ARTIST'] = newArtist # Replaces the artist(s) with the new artist(s)

        if "3" in choice:
            print(f"Current audio file album is: {cleanOutput(audio.tags.get('ALBUM'))}") # Shows current album name
            newAlbum = input("Enter the new album: ") # Takes in new album name
            audio['ALBUM'] = newAlbum # Replaces the album name with the new album name
        
        audio.save() # Saves the changes to the audio file