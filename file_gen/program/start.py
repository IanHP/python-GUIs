import tkinter_help as tkh

from gui.generation import * 
from gui.end import *

from program.file_gen import *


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


    #folder path
    folder_path = data["file_path"]
    start_num = int(data["start_num"])
    end_num = int(data["end_num"])
    file_data = data["file_data"]
    
    folder_path = folder_path.replace('"','')

    program_file_gen(folder_path, file_data, start_num, end_num)
    
    #set to complete scene
    tkh.destroy(widget_list)
    gui_end(WINDOW)
