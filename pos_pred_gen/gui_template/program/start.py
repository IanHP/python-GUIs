import tkinter_help as tkh

from gui.generation import * 
from gui.end import *

from program.create_pred import *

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


    #create the pos predicate
    file_path = data["file_path"]
    file_path = file_path.replace('"','')

    program_create_pred(data, file_path)


    #set to complete scene
    tkh.destroy(widget_list)
    gui_end(WINDOW)
