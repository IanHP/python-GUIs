import tkinter_help as tkh

from gui.generation import * 
from gui.end import *
from program.test import test
from program.write import start_write

def program_start(WINDOW, data):
    """Once all the data has be inserted, this is the code that runs off
    of it.

    Args:
        WINDOW (window): the main GUI window open
        data (dictionary): dictionary that holds all of data from the GUI. 
            Ex: data['widget_name'] will give the data for the widget 'widget_name'
    """


    #set to the 'code running scene;
    widget_list = gui_generation(WINDOW, data)


    #actual code here. Use info stored in data 
    if "selected" in data["fig_show"]:
        test(data)
    if "selected" in data["fig_save"]:
        file = data["file_name"]
        start_write(file, data)
    
    #set to complete scene
    tkh.destroy(widget_list)
    gui_end(WINDOW)
