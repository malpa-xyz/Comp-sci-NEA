from pathlib import Path
from mutagen.flac import FLAC # For flac files
from mutagen.id3 import ID3

songPathMP3 = Path("Backend\\Music\\Cherry Bracelets.mp3") 
songPathFLAC = Path("Backend\\Music\\Cherry Bracelets.flac") 
def viewMetadataMP3(songPath):
    audio = ID3(songPath)
    print(audio.pprint())

def viewMetadataFLAC(songPath):
    audio = FLAC(songPath)
    print(audio.pprint())

viewMetadataMP3(songPathMP3)
print("\n\n")
viewMetadataFLAC(songPathFLAC)

# ID3 Metadata:
"""
APIC=cover front,  (image/jpeg, 175768 bytes)
TALB=Working on Dying
TCON=Rap
TDRC=2017
TIT2=Cherry Bracelets
TPE1=Bladee\Yung Lean\Ecco2k
TPE2=Bladee
TRCK=1
TXXX=RELEASEDATE=2017-12-28
"""

# FLAC Metadata:
"""
FLAC, 178.03 seconds, 44100 Hz (audio/flac)
RELEASEDATE=2017-12-28
encoder=Lavf63.1.101
TITLE=Cherry Bracelets
ARTIST=Bladee
ARTIST=Yung Lean
ARTIST=Ecco2k
ALBUM=Working on Dying
GENRE=Rap
ALBUMARTIST=Bladee
DATE=2017
TRACKNUMBER=1
"""