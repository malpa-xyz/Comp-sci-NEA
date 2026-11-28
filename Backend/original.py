import subprocess # For clearing the terminal
from mutagen.flac import FLAC # For flac files
from mutagen.id3 import ID3, TIT2, TPE1, TALB # For mp3 files

subprocess.run(["cls"], shell=True, check=False) # Clears terminal

def cleanOutput(value):
    def normalise(item):
        if isinstance(item, (list, tuple)):
            return ", ".join(normalise(part) for part in item)
        if hasattr(item, 'text'):
            return normalise(item.text)
        return str(item).replace('\\', ', ')

    if isinstance(value, list):
        return ", ".join(normalise(item) for item in value)
    return normalise(value)
# Doesn't work on mp3 artists but works on flac

# directory = input("Enter the directory path (Backend\\Music): ") # Asks for directory (Backend\\Music is for testing purposes)
# song = input("Enter the song name: ") # Asks for song name

# debugging
directory = "Backend\\Music" 
song = "Cherry Bracelets.mp3"

fileType = song.split(".")[-1].lower() # Gets the file type of the song by taking everything after the last dot

# actionChoice = input("Select whether you want to\n1. Edit the meta data\n2. View the metadata\n Enter your choice(1-2): ") # Choose if you want to edit or view metadata
# if actionChoice == "2":
#     choice1 = input("Select what metadata you want to edit:\n1. Audio file title\n2. Audio file artist\n3. Audio file album\nEnter your choices seperated by a comma and a space (1-3): ") # Choose what you want to edit
# if actionChoice == "2":
#     choice2 = input("Select what file information you want to see:\n1. Audio file title\n2. Audio file artist\n3. Audio file album\nEnter your choices seperated by a comma and a space (1-3): ") # Choose what metadata you want to view

# debugging
actionChoice = "2"
choice1 = "3"
choice2 = "1,2,3"

if fileType == "mp3": # If the file is an mp3
    audio = ID3(f"{directory}\\{song}") # Sets audio to the mp3 file in the directory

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
        if choice2.find("1") != -1: # If the user wants to view the title, using find method so that the user can select multiple metadata values to view
            print(f"Audio file title: {cleanOutput(audio.getall('TIT2'))}") # Shows the title
        if choice2.find("2") != -1: # If the user wants to view the artist(s)
            print(f"Audio file artist: {cleanOutput(audio.getall('TPE1'))}") # Shows the artist(s)
            print(f"Audio file artist: {audio.getall('TPE1')}") # debugging
        if choice2.find("3") != -1: # If the user wants to view the album name
            print(f"Audio file album: {cleanOutput(audio.getall('TALB'))}") # Shows the album name

if fileType == "flac": # If the file is a flac
    audio = FLAC(f"{directory}\\{song}") # Sets audio to the flac file in the directory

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
        if choice2.find("1") != -1: # If the user wants to view the title
            print(f"Audio file title: {cleanOutput(audio.tags.get('TITLE'))}") # Shows the title
        if choice2.find("2") != -1: # If the user wants to view the artist(s)
            print(f"Audio file artist: {cleanOutput(audio.tags.get('ARTIST'))}") # Shows the artist(s)
        if choice2.find("3") != -1: # If the user wants to view the album name
            print(f"Audio file album: {cleanOutput(audio.tags.get('ALBUM'))}") # Shows the album name


import subprocess # For clearing the terminal
from mutagen.flac import FLAC # For flac files
from mutagen.id3 import ID3, TIT2, TPE1, TALB # For mp3 files

subprocess.run(["cls"], shell=True, check=False) # Clears terminal

def cleanOutput(value):
    if value is None:
        return "Empty"
    if isinstance(value, list):
        return ", ".join(str(item) for item in value)
    return str(value).replace('/', ', ') # Replaces forward slashes with commas for formatting purposes
# Doesn't work on mp3 artists but works on flac


# directory = input("Enter the directory path (Backend\\Music): ") # Asks for directory (Backend\\Music is for testing purposes)
# song = input("Enter the song name: ") # Asks for song name

# debugging
directory = "Backend\\Music" 
song = "Cherry Bracelets.mp3"

fileType = song.split(".")[-1].lower() # Gets the file type of the song by taking everything after the last dot

# actionChoice = input("Select whether you want to\n1. Edit the meta data\n2. View the metadata\n Enter your choice(1-2): ") # Choose if you want to edit or view metadata
# if actionChoice == "2":
#     choice1 = input("Select what metadata you want to edit:\n1. Audio file title\n2. Audio file artist\n3. Audio file album\nEnter your choices seperated by a comma and a space (1-3): ") # Choose what you want to edit
# if actionChoice == "2":
#     choice2 = input("Select what file information you want to see:\n1. Audio file title\n2. Audio file artist\n3. Audio file album\nEnter your choices seperated by a comma and a space (1-3): ") # Choose what metadata you want to view

# debugging
actionChoice = "1"
choice1 = "1"
choice2 = "1,2,3"

if fileType == "mp3": # If the file is an mp3
    audio = ID3(f"{directory}\\{song}") # Sets audio to the mp3 file in the directory

    if actionChoice == "1": # If the user wants to edit metadata
        if choice1 == "1": # If the user wants to edit the title
            print(f"Current audio file title is: {cleanOutput(audio.getall('TIT2'))}") # Shows current title
            newTitle = input("Enter the new title: ") # Takes in new title
            audio.add(TIT2(encoding=3, text=newTitle)) # Replaces the title with the new title   

        if choice1 == "2": # If the user wants to edit the artist
            print(f"Current audio file artist is: {cleanOutput(audio.getall('TPE1'))}") # Shows current artist(s)
            newArtist = input("Enter the new artist: ") # Takes in new artist
            audio.add(TPE1(encoding=3, text=newArtist)) # Replaces the artist(s) with the new artist(s)

        if choice1 == "3":
            print(f"Current audio file album is: {cleanOutput(audio.getall('TALB'))}") # Shows current album name
            newAlbum = input("Enter the new album: ") # Takes in new album name
            audio.add(TALB(encoding=3, text=newAlbum)) # Replaces the album name with the new album name

    if actionChoice == "2": # If the user wants to view metadata
        if choice2.find("1") != -1: # If the user wants to view the title, using find method so that the user can select multiple metadata values to view
            print(f"Audio file title: {cleanOutput(audio.getall('TIT2'))}") # Shows the title
        if choice2.find("2") != -1: # If the user wants to view the artist(s)
            print(f"Audio file artist: {cleanOutput(audio.getall('TPE1'))}") # Shows the artist(s)
        if choice2.find("3") != -1: # If the user wants to view the album name
            print(f"Audio file album: {cleanOutput(audio.getall('TALB'))}") # Shows the album name

if fileType == "flac": # If the file is a flac
    audio = FLAC(f"{directory}\\{song}") # Sets audio to the flac file in the directory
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

    if actionChoice == "2": # If the user wants to view metadata
        if choice2.find("1") != -1: # If the user wants to view the title
            print(f"Audio file title: {cleanOutput(audio.tags.get('TITLE'))}") # Shows the title
        if choice2.find("2") != -1: # If the user wants to view the artist(s)
            print(f"Audio file artist: {cleanOutput(audio.tags.get('ARTIST'))}") # Shows the artist(s)
        if choice2.find("3") != -1: # If the user wants to view the album name
            print(f"Audio file album: {cleanOutput(audio.tags.get('ALBUM'))}") # Shows the album name
    