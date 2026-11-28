from Backend.Utilities.formatting import cleanOutput
from Utilities.file_input import getSong
from mutagen.flac import FLAC # For flac files
from mutagen.id3 import ID3 # For mp3 files
from pathlib import Path


def viewMetadataMP3(choice):
    audio = ID3(getSong()) # Sets audio to the mp3 file, calls getSong function to get the song path from the user

    if "1" in choice: # If the user wants to view the title, using find method so that the user can select multiple metadata values to view
        print(f"Audio file title: {cleanOutput(audio.getall('TIT2'))}") # Shows the title
    if "2" in choice: # If the user wants to view the artist(s)
        print(f"Audio file artist: {cleanOutput(audio.getall('TPE1'))}") # Shows the artist(s)
    if "3" in choice: # If the user wants to view the album name
        print(f"Audio file album: {cleanOutput(audio.getall('TALB'))}") # Shows the album name


def viewMetadataFLAC(choice):
    audio = FLAC(getSong()) # Sets audio to the flac file, calls getSong function to get the song path from the user

    if "1" in choice: # If the user wants to view the title
        print(f"Audio file title: {cleanOutput(audio.tags.get('TITLE'))}") # Shows the title
    if "2" in choice: # If the user wants to view the artist(s)
        print(f"Audio file artist: {cleanOutput(audio.tags.get('ARTIST'))}") # Shows the artist(s)
    if "3" in choice: # If the user wants to view the album name
        print(f"Audio file album: {cleanOutput(audio.tags.get('ALBUM'))}") # Shows the album name