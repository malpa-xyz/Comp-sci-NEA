import subprocess # For clearing the terminal

def clearTerminal():
    subprocess.run(["cls"], shell=True, check=False) # Clears terminal