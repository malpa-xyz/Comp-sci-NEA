from Backend.Utilities.formatting import cleanOutput
from mutagen.flac import FLAC # For flac files
from mutagen.id3 import ID3 # For mp3 files


def viewMetadataMP3(songPath, choice):
    audio = ID3(songPath) # Creates an ID3 object for the mp3 file at the given song

    if "1" in choice: # If the user wants to view the title, using find method so that the user can select multiple metadata values to view
        print(f"Audio file title: {cleanOutput(audio.getall('TIT2'))}") # Shows the title
    if "2" in choice: # If the user wants to view the artist(s)
        print(f"Audio file artist: {cleanOutput(audio.getall('TPE1'))}") # Shows the artist(s)
    if "3" in choice: # If the user wants to view the album name
        print(f"Audio file album: {cleanOutput(audio.getall('TALB'))}") # Shows the album name
    if "4" in choice: # If the user wants to view the album artist
        print(f"Audio file album artist: {cleanOutput(audio.getall('TPE2'))}") # Shows the album artist
    if "5" in choice: # If the user wants to view the album date
        print(f"Audio file album date: {cleanOutput(audio.getall('TDRC'))}") # Shows the album date
    if "6" in choice: # If the user wants to view the track number
        print(f"Audio file track number: {cleanOutput(audio.getall('TRCK'))}") # Shows the track number
    if "7" in choice: # If the user wants to view the genre
        print(f"Audio file genre: {cleanOutput(audio.getall('TCON'))}") # Shows the genre


def viewMetadataFLAC(songPath, choice):
    audio = FLAC(songPath) # Creates an FLAC object for the mp3 file at the given song

    if "1" in choice: # If the user wants to view the title
        print(f"Audio file title: {cleanOutput(audio.tags.get('TITLE'))}") # Shows the title
    if "2" in choice: # If the user wants to view the artist(s)
        print(f"Audio file artist: {cleanOutput(audio.tags.get('ARTIST'))}") # Shows the artist(s)
    if "3" in choice: # If the user wants to view the album name
        print(f"Audio file album: {cleanOutput(audio.tags.get('ALBUM'))}") # Shows the album name
    if "4" in choice: # If the user wants to view the album artist
        print(f"Audio file album artist: {cleanOutput(audio.tags.get('ALBUMARTIST'))}") # Shows the album artist
    if "5" in choice: # If the user wants to view the album date
        print(f"Audio file album date: {cleanOutput(audio.tags.get('DATE'))}") # Shows the album date
    if "6" in choice: # If the user wants to view the track number
        print(f"Audio file track number: {cleanOutput(audio.tags.get('TRACKNUMBER'))}") # Shows the track number
    if "7" in choice: # If the user wants to view the genre
        print(f"Audio file genre: {cleanOutput(audio.tags.get('GENRE'))}") # Shows the genre