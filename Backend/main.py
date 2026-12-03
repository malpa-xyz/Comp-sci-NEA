from Backend.Metadata.metadata_writer import editMetadataFLAC, editMetadataMP3 # For editing the metadata of the audio files
from Backend.Metadata.metadata_reader import viewMetadataMP3, viewMetadataFLAC # For viewing the metadata of the audio files
from Backend.Utilities.terminal import clearTerminal # For clearing the terminal
from mutagen.flac import FLAC # For flac files
from mutagen.id3 import ID3 # For mp3 files
from Backend.Utilities.file_input import getSong # For getting the song path from the user

clearTerminal() 

def getFileType(song):
    return song.split(".")[-1].lower() # Gets the file type of the song by taking everything after the last dot

songPath = getSong() # Calls the getSong function from file_input.py to get the song path from the user

def getActionChoice():
    while True:
        actionChoice = int(input(
            "\nSelect whether you want to:\n\n"
            "1. Edit the metadata\n"
            "2. View the metadata\n\n"
            "Enter your choice (1-2): "
        ).strip()) 
        
        if actionChoice == 1 or actionChoice == 2: # If the user enters a valid choice (1 or 2), break the loop
            break

        print("Invalid choice. Please enter 1 or 2.") # Error message for invalid choice

    if actionChoice == 1:
        choice = input("\nSelect what metadata you want to edit (split with commas):" 
            "\n\n1. Audio file title\n" 
            "2. Audio file artist\n" 
            "3. Audio file album\n" 
            "4. Audio file album artist\n" 
            "5. Audio file album date\n" 
            "6. Audio file track number\n" 
            "7. Audio file genre\n\n" 
            "Enter your choice (1-7, choose one): "
        ) # Choose what you want to edit

    if actionChoice == 2:
        choice = input("\nSelect what metadata you want to view (split with commas): " 
            "\n\n1. Audio file title\n" 
            "2. Audio file artist\n" 
            "3. Audio file album\n" 
            "4. Audio file album artist\n" 
            "5. Audio file album date\n" 
            "6. Audio file track number\n" 
            "7. Audio file genre\n\n" 
            "Enter your choice (1-7, choose one): "
        ) # Choose what you want to view

    choices = {item.strip() for item in choice.split(",")}
    
    return actionChoice, choices

def program():
    actionChoice, choices = getActionChoice() # Gets the user's choice of action and metadata to edit/view

    if getFileType(songPath.name) == "mp3": # If the file is an mp3
        if actionChoice == 1: # If the user wants to edit metadata
            editMetadataMP3(songPath, choices) # Calls the editMetadataMP3 function from metadata_writer.py to edit the metadata of the mp3 file  

        if actionChoice == 2: # If the user wants to view metadata
            viewMetadataMP3(songPath, choices) # Calls the viewMetadataMP3 function from metadata_reader.py to view the metadata of the mp3 file
            
    if getFileType(songPath.name) == "flac": # If the file is a flac
        if actionChoice == 1: # If the user wants to edit metadata
            editMetadataFLAC(songPath, choices) # Calls the editMetadataFLAC function from metadata_writer.py to edit the metadata of the flac file

        if actionChoice == 2: # If the user wants to view metadata
            viewMetadataFLAC(songPath, choices) # Calls the viewMetadataFLAC function from metadata_reader.py to view the metadata of the flac file

program() # Runs the program