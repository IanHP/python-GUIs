import tkinter_help as tkh

from gui.generation import * 
from gui.end import *

from program.playlist import *
from program.album import *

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
    folder_path = data["folder_path"]
    folder_path = folder_path.replace('"', "")
    playlist_name = data["playlist_name"]
    folder_type = data["folder_type"]

    if "artist" in data.keys():
        artist = data["artist"]


    #create an album
    if folder_type == "playlist":
        program_playlist(folder_path, playlist_name)
    elif folder_type == "album": 
        program_album(folder_path, playlist_name, artist)


    
    #set to complete scene
    tkh.destroy(widget_list)
    gui_end(WINDOW)
