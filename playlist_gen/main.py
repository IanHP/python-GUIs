
import tkinter as tk
import tkinter.ttk as ttk

#import packages / modules
from gui.start import *


if __name__ == '__main__':
    """Sets up the main window, and holds the main loop
    """
    #creates the window
    WINDOW = tk.Tk()

    #edit the window 
    WINDOW.geometry('600x750')
    WINDOW.title('Playlist Generator')

    #main vars
    data = {} #holds all of the outputs from widgets in a dictionary
    data["folder_path"] = ""
    data["preset"] = "reset"
    data["number"] = "None"
    data["album"] = "None"
    data["artist"] = "None"
    data["track_name"] = "None"
    data["album_art"] = "None"
    data["genre"] = "None"
    data["file_name"] = "None"
    data["disc"] = ()

    #initial GUI
    gui_start(WINDOW, data)

    #main loop
    WINDOW.mainloop()
