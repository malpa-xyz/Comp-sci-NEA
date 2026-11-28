from Backend.Utilities.formatting import cleanOutput

def viewMetadataMP3(audio, choice):
    if choice.find("1") != -1: # If the user wants to view the title, using find method so that the user can select multiple metadata values to view
        print(f"Audio file title: {cleanOutput(audio.getall('TIT2'))}") # Shows the title
    if choice.find("2") != -1: # If the user wants to view the artist(s)
        print(f"Audio file artist: {cleanOutput(audio.getall('TPE1'))}") # Shows the artist(s)
    if choice.find("3") != -1: # If the user wants to view the album name
        print(f"Audio file album: {cleanOutput(audio.getall('TALB'))}") # Shows the album name


def viewMetadataFLAC(audio, choice):
    if choice.find("1") != -1: # If the user wants to view the title
        print(f"Audio file title: {cleanOutput(audio.tags.get('TITLE'))}") # Shows the title
    if choice.find("2") != -1: # If the user wants to view the artist(s)
        print(f"Audio file artist: {cleanOutput(audio.tags.get('ARTIST'))}") # Shows the artist(s)
    if choice.find("3") != -1: # If the user wants to view the album name
        print(f"Audio file album: {cleanOutput(audio.tags.get('ALBUM'))}") # Shows the album name