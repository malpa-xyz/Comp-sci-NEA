def cleanOutput(input):
    if isinstance(input, list): # Checks if input is a list 
        return ", ".join(str(item) for item in input) # If its a list it joins the items with a comma and a space and ensures the input is returned as a string
    return str(input).replace('\\', ', ') # Replaces backslashes with commas and ensures the input is returned as a string
# Doesn't work on mp3 artists but works on flac