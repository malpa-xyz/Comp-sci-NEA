import subprocess # For clearing the terminal
from mutagen.flac import FLAC # For flac files
from mutagen.id3 import ID3, TIT2, TPE1, TALB # For mp3 files
from pathlib import Path
from Backend.Metadata import metadata_reader

def clearTerminal():
    subprocess.run(["cls"], shell=True, check=False) # Clears terminal

clearTerminal() 

def cleanOutput(input):
    if isinstance(input, list): # Checks if input is a list 
        return ", ".join(str(item) for item in input) # If its a list it joins the items with a comma and a space and ensures the input is returned as a string
    return str(input).replace('\\', ', ') # Replaces backslashes with commas and ensures the input is returned as a string
# Doesn't work on mp3 artists but works on flac

def getSong():
    acceptedFormats = [".mp3", ".flac"] # Accepted file formats

    while True: # Loop ensures they enter a valid directory path and song name before continuing
        directory = input("\nEnter the directory path (e.g., Backend\\Music): ").strip() # Asks for directory (Backend\\Music is for testing purposes), and strips and whitespace
        if not directory: # If user doesn't enter anything
            print("Directory path cannot be empty. Please enter a directory path.") # Error message
            continue # Repeats the loop

        directoryPath = Path(directory) # Converts the directory string to a Path object

        if not directoryPath.exists(): # If the directory path doesn't exist
            print("Error:\n\nDirectory does not exist. Please enter a valid directory path.") # Error message
            continue # Repeats the loop

        if not directoryPath.is_dir(): # If the path is not a directory
            print("Error:\n\nThis is not a directory (folder). Please enter a valid directory path.") # Error message
            continue # Repeats the loop

        while True: # Loop ensures they enter a valid song name before continuing, inside the directory path loop so that they can re-enter a song name if they make a mistake without having to re-enter the directory path
            song = input("Enter the song name (e.g., Cherry Bracelets.mp3, Cherry Bracelets.flac): ").strip() # Asks for song name, and strips any whitespace
            if not song: # If user doesn't enter anything
                print("Song name cannot be empty. Please enter a song name.") # Error message
                continue # Repeats the loop

            songPath = directoryPath / song # Combines the directory path and song name into a full path

            if not songPath.exists(): # If the song path doesn't exist
                print("Error:\n\nSong does not exist in the specified directory. Please enter a valid song name.") # Error message
                continue # Repeats the loop

            if songPath.suffix.lower() not in acceptedFormats: # If the song path doesn't have an accepted file format
                print("Error:\n\nInvalid file format. Accepted formats are: .mp3, .flac") # Error message
                continue # Repeats the loop

            return songPath  # Returns the full path of the song if all checks pass, this will change in futrure versions as directories will be used multiple times for batch editing and importing


def getFileType(song):
    return song.split(".")[-1].lower() # Gets the file type of the song by taking everything after the last dot

def getActionChoice():
    actionChoice = input("\nSelect whether you want to:\n\n1. Edit the meta data\n2. View the metadata\n\nEnter your choice(1-2): ") # Choose if you want to edit or view metadata
    if actionChoice == "1":
        choice1 = input("\nSelect what metadata you want to edit:\n\n1. Audio file title\n2. Audio file artist\n3. Audio file album\n\nEnter your choice (1-3, choose one): ") # Choose what you want to edit
    if actionChoice == "2":
        choice2 = input("\nSelect what file information you want to see:\n\n1. Audio file title\n2. Audio file artist\n3. Audio file album\n\nEnter your choices seperated by a comma and a space (1-3): ") # Choose what metadata you want to view
    return actionChoice, choice1, choice2
# debugging
# actionChoice = "2"
# choice1 = "3"
# choice2 = "1,2,3"

def program():
    songPath = getSong() # Gets the full path of the song from the user
    actionChoice, choice1, choice2 = getActionChoice() # Gets the user's choice of action and metadata to edit/view

    if getFileType(songPath.name) == "mp3": # If the file is an mp3
        audio = ID3(songPath) # Sets audio to the mp3 file

        if actionChoice == "1": # If the user wants to edit metadata
            if choice1 == "1": # If the user wants to edit the title
                print(f"Current audio file title is: {cleanOutput(audio.getall('TIT2'))}") # Shows current title
                newTitle = input("Enter the new title: ") # Takes in new title
                audio.setall('TIT2', [TIT2(encoding=3, text=newTitle)]) # Replaces the title with the new title   

            if choice1 == "2": # If the user wants to edit the artist
                print(f"Current audio file artist is: {cleanOutput(audio.getall('TPE1'))}") # Shows current artist(s)
                newArtist = input("Enter the new artist: ") # Takes in new artist
                audio.setall('TPE1', [TPE1(encoding=3, text=newArtist)]) # Replaces the artist(s) with the new artist(s)

            if choice1 == "3":
                print(f"Current audio file album is: {cleanOutput(audio.getall('TALB'))}") # Shows current album name
                newAlbum = input("Enter the new album: ") # Takes in new album name
                audio.setall('TALB', [TALB(encoding=3, text=newAlbum)]) # Replaces the album name with the new album name
                
            audio.save() # Saves the changes to the audio file

        if actionChoice == "2": # If the user wants to view metadata
            metadata_reader.viewMetadataMP3(audio, choice2) # Calls the viewMetadataMP3 function from metadata_reader.py to view the metadata of the mp3 file
            
    if getFileType(songPath.name) == "flac": # If the file is a flac
        audio = FLAC(songPath) # Sets audio to the flac file

        if actionChoice == "1": # If the user wants to edit metadata
            if choice1 == "1": # If the user wants to edit the title
                print(f"Current audio file title is: {cleanOutput(audio.tags.get('TITLE'))}") # Shows current title
                newTitle = input("Enter the new title: ") # Takes in new title
                audio['TITLE'] = newTitle # Replaces the title with the new title

            if choice1 == "2":
                print(f"Current audio file artist is: {cleanOutput(audio.tags.get('ARTIST'))}") # Shows current artist(s)
                newArtist = input("Enter the new artist: ") # Takes in new artist
                audio['ARTIST'] = newArtist # Replaces the artist(s) with the new artist(s)

            if choice1 == "3":
                print(f"Current audio file album is: {cleanOutput(audio.tags.get('ALBUM'))}") # Shows current album name
                newAlbum = input("Enter the new album: ") # Takes in new album name
                audio['ALBUM'] = newAlbum # Replaces the album name with the new album name
            
            audio.save() # Saves the changes to the audio file

        if actionChoice == "2": # If the user wants to view metadata
            metadata_reader.viewMetadataFLAC(audio, choice2) # Calls the viewMetadataFLAC function from metadata_reader.py to view the metadata of the flac file

program() # Runs the program