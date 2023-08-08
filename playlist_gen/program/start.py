import tkinter_help as tkh

from gui.generation import * 
from gui.end import *

from program.gen import *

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
    album_art = data["album_art"]
    genre = data["genre"]
    file_name = data["file_name"]
    disc = data["disc"]

    if "input_artist" in data.keys():
        input_artist = data["input_artist"]
    else:
        input_artist = ""
    
    if "input_album" in data.keys():
        input_album = data["input_album"]
    else:
        input_album = ""
    
    if "input_art" in data.keys():
        input_art = data["input_art"]
    else:
        input_art = ""
    
    if "input_genre" in data.keys():
        input_genre = data["input_genre"]
    else:
        input_genre = ""


    #create an album
    program_gen(folder_path, number, album, artist, track_name, album_art, genre, file_name, disc, input_artist, input_album, input_art, input_genre)

    #program_playlist(folder_path, playlist_name)
    #program_album(folder_path, playlist_name, artist)


    
    #set to complete scene
    tkh.destroy(widget_list)
    gui_end(WINDOW)
