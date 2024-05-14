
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
    WINDOW.title('Graph Maker 3k')

    #main vars
    data = { #holds all of the outputs from widgets in a dictionary
        "fig_type":"single",
        "fig_width":"6.4",
        "fig_height":"4.8",
        "row_c":"",
        "column_c":"",
        "mosaic":"",
        "fig_show":(),
        "fig_save":(),
        "graphs":[]

    } 

    #initial GUI
    gui_start(WINDOW, data)

    #main loop
    WINDOW.mainloop()
