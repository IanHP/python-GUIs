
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
    WINDOW.geometry('500x600')
    WINDOW.title('Position Predicate Generator')

    #main vars
    data = {} #holds all of the outputs from widgets in a dictionary

    #initial GUI
    gui_start(WINDOW, data)

    #main loop
    WINDOW.mainloop()
