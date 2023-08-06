import tkinter_help as tkh

from gui.generation import * 
from gui.end import *

from program.genalph import *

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
    
    number = data["number"]
    album = data["album"]
    artist = data["artist"]
    track_name = data["track_name"]
    file_name = data["file_name"]

    if "input_artist" in data.keys():
        input_artist = data["input_artist"]
    else:
        input_artist = ""
    
    if "input_album" in data.keys():
        input_album = data["input_album"]
    else:
        input_album = ""


    #create an album
    program_genalph(folder_path, number, album, artist, track_name, file_name, input_artist, input_album)

    #program_playlist(folder_path, playlist_name)
    #program_album(folder_path, playlist_name, artist)


    
    #set to complete scene
    tkh.destroy(widget_list)
    gui_end(WINDOW)
