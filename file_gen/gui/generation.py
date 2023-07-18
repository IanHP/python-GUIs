import tkinter as tk
import tkinter.ttk as ttk
import numpy as np
import tkinter_help as tkh


## THE DISPLAY OF THE GUI ##
#here so that the IntVars load correctly :/
var1 = {}

def gui_generation(WINDOW, data):
    """The second frame of the GUI
    """
    #setup up main variables
    widget_list = [] #list of every widget. 1d = each row. 2d = each widget
    
    #title at the top
    title = ttk.Label(
        WINDOW,
        anchor=tk.E,
        text="Code Running...",
        font=("Helvetica","16","bold")
    )
    widget_list.append([{"widget":title,"columnspan":5}])

    #place everything
    tkh.place_widgets(WINDOW, widget_list)

    #since this is run as a script, and not as an event, the widget list must be returned so the rest of the script can use it.
    return widget_list

## THE DISPLAY OF THE GUI ##



