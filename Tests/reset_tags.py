from Backend.Utilities.terminal import clearTerminal 
from mutagen.id3 import ID3, TIT2, TPE1, TPE2, TALB, TDRC, TRCK, TCON
from mutagen.flac import FLAC


##################
### RESET TAGS ###
##################

def editMetadataMP3():
    audio = ID3("Backend\\Music\\Cherry Bracelets.mp3")
    audio.setall('TIT2', [TIT2(encoding=3, text="Cherry Bracelets")])
    audio.setall('TPE1', [TPE1(encoding=3, text="Bladee \\\\ Yung Lean \\\\ Ecco2k")])
    audio.setall('TALB', [TALB(encoding=3, text="Working on Dying")])
    audio.setall('TPE2', [TPE2(encoding=3, text="Bladee")]) 
    audio.setall('TDRC', [TDRC(encoding=3, text="2017")]) 
    audio.setall('TRCK', [TRCK(encoding=3, text="8")]) 
    audio.setall('TCON', [TCON(encoding=3, text="Rap")])
    print(audio.pprint())
    audio.save() 

def editMetadataFLAC():
    audio = FLAC("Backend\\Music\\Cherry Bracelets.flac") 
    audio['TITLE'] = "Cherry Bracelets" 
    audio['ARTIST'] = "Bladee / Yung Lean / Ecco2k" 
    audio['ALBUM'] = "Working on Dying"
    audio['ALBUMARTIST'] = "Bladee"
    audio['DATE'] = "2017"
    audio['TRACKNUMBER'] = "8"
    audio['GENRE'] = "Rap"
    print(audio.pprint())
    audio.save()

def resetTags():
    clearTerminal() 
    print("----------------------\n--- RESETTING TAGS ---\n----------------------\n")
    editMetadataMP3() 
    print("\n----------------------------------------------------------\n")
    editMetadataFLAC()
    print("\nTags have been reset to the original values.\n")
    return True

resetTags()