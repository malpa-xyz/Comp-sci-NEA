from pathlib import Path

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

        while True: 

            # Loop ensures they enter a valid song name before continuing, 
            # inside the directory path loop so that they can re-enter a song name
            # if they make a mistake without having to re-enter the directory path
            
            song = input("Enter the song name (e.g., Cherry Bracelets.mp3, Cherry Bracelets.flac)" 
                "(if this is the wrong directory press Enter): ").strip() # Asks for song name, and strips any whitespace
            
            if not song: # If user doesn't enter anything
                break # Breaks the song name loop if they don't enter anything, allowing them to re-enter the directory path

            songPath = directoryPath / song # Combines the directory path and song name into a full path

            if not songPath.is_file(): # If the song  doesn't exist
                print("Error:\n\nSong does not exist in the specified directory. Please enter a valid song name.") # Error message
                continue # Repeats the loop

            if songPath.suffix.lower() not in acceptedFormats: # If the song path doesn't have an accepted file format
                print("Error:\n\nUnsupported file format. Accepted formats are: .mp3, .flac") # Error message
                continue # Repeats the loop

            return songPath 
            # Returns the full path of the song if all checks pass, 
            # this will change in futrure versions as directories will
            # be used multiple times for batch editing and importing
