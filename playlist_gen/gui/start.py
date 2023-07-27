import tkinter as tk
import tkinter.ttk as ttk
import numpy as np
import tkinter_help as tkh

from program.start import * 

## LIST OF FUNCTIONS USED IN THIS GUI ##
def next_page(WINDOW, widget_list, data):

    #save all of the data
    data = tkh.save_data(widget_list, data)

    #reset this page
    tkh.destroy(widget_list)

    #setup next page
    program_start(WINDOW, data)

def switch_alb_play(WINDOW, widget_list, data):

    #save all of the data
    data = tkh.save_data(widget_list, data)

    #reset this page
    tkh.destroy(widget_list)

    #setup next page
    gui_start(WINDOW, data)

def switch_info(WINDOW, widget_list, data):

    data["extra_info"] = data["extra_info"] + 1
    if data["extra_info"] >= 2: data["extra_info"] = 0

    #save all of the data
    data = tkh.save_data(widget_list, data)

    #reset this page
    tkh.destroy(widget_list)

    #setup next page
    gui_start(WINDOW, data)

## LIST OF FUNCTIONS USED IN THIS GUI ##


## THE DISPLAY OF THE GUI ##
#here so that the IntVars load correctly :/
var1 = {}

def gui_start(WINDOW, data):
    """The first frame of the GUI
    """

    #setup up main variables
    widget_list = [] #list of every widget. 1d = each row. 2d = each widget
    
    #title at the top
    title = ttk.Label(
        WINDOW,
        anchor=tk.E,
        text="Playlist Generator",
        font=("Helvetica","16","bold")
    )
    widget_list.append([{"widget":title,"columnspan":5}])

    #get file path
    label = ttk.Label(WINDOW, anchor=tk.CENTER, text="Folder Path: ")
    entry = ttk.Entry(WINDOW, text = 'folder')
    widget_list.append([{"widget":label,"columnspan":1}, {"widget":entry,"columnspan":1,"name":"folder_path"}])    
    label = ttk.Label(WINDOW, anchor=tk.CENTER, text="*can include \" & should NOT end with a \\")
    widget_list.append([{"widget":label,"columnspan":3}])    

  
    #get name of playlist
    if data["folder_type"] == "playlist":
        label = ttk.Label(WINDOW, anchor=tk.CENTER, text="Playlist Name: ")
    else:
        label = ttk.Label(WINDOW, anchor=tk.CENTER, text="Album Name: ")        
    entry = ttk.Entry(WINDOW, text = 'playlist')
    widget_list.append([{"widget":label,"columnspan":1}, {"widget":entry,"columnspan":1,"name":"playlist_name"}]) 

    #artist name
    if data["folder_type"] == "album":
        label = ttk.Label(WINDOW, anchor=tk.CENTER, text="Artist Name: ")
        entry = ttk.Entry(WINDOW, text = 'artist')
        widget_list.append([{"widget":label,"columnspan":1}, {"widget":entry,"columnspan":1,"name":"artist"}])     
    
    #line
    line = ttk.Label(
        WINDOW,
        anchor=tk.E,
        text="-------------------------------------"
    )
    widget_list.append([{"widget":line,"columnspan":50}]) 
    
    ##creating album or playlist
    button_var = tk.StringVar(WINDOW, data["folder_type"])
    var1["test"] = button_var
    
    #Creates a playlist
    button1 = ttk.Radiobutton(text="Create a playlist: ", variable = button_var, value = "playlist", command=lambda:switch_alb_play(WINDOW, widget_list, data))
    widget_list.append([{"widget":button1,"name":"folder_type","button_var":button_var}])
    label = ttk.Label(WINDOW, anchor=tk.CENTER, text="*Will create a playlist of songs from different albums. Songs must be already have metadata.")
    widget_list.append([{"widget":label,"columnspan":90}]) 

    #Creates an album
    button1 = ttk.Radiobutton(text="Create an album: ", variable = button_var, value = "album", command=lambda:switch_alb_play(WINDOW, widget_list, data))
    widget_list.append([{"widget":button1,"name":"folder_type","button_var":button_var}])
    label = ttk.Label(WINDOW, anchor=tk.CENTER, text="*Will create an album from songs without metadata. Song name must have '[number] [title]' format.")
    widget_list.append([{"widget":label,"columnspan":90}])  
    label = ttk.Label(WINDOW, anchor=tk.CENTER, text="*Ex: 26 Dead Ringer")
    widget_list.append([{"widget":label,"columnspan":90}])  
    
    #line
    line = ttk.Label(
        WINDOW,
        anchor=tk.E,
        text="-------------------------------------"
    )
    widget_list.append([{"widget":line,"columnspan":50}]) 

    ##extra info
    #asd
    if data["folder_type"] == "album" and data["extra_info"] == 1:
        label = ttk.Label(WINDOW, anchor=tk.CENTER, text=" - Song Name: the original name")
        widget_list.append([{"widget":label,"columnspan":90}]) 
        label = ttk.Label(WINDOW, anchor=tk.CENTER, text=" - Song Number: number in song name")
        widget_list.append([{"widget":label,"columnspan":90}])     
        label = ttk.Label(WINDOW, anchor=tk.CENTER, text=" - Title: name in song name")
        widget_list.append([{"widget":label,"columnspan":90}])  
        label = ttk.Label(WINDOW, anchor=tk.CENTER, text=" - Artists: input artist")
        widget_list.append([{"widget":label,"columnspan":90}])  
        label = ttk.Label(WINDOW, anchor=tk.CENTER, text=" - Album: input name")
        widget_list.append([{"widget":label,"columnspan":90}]) 
    if data["folder_type"] == "playlist" and data["extra_info"] == 1:
        label = ttk.Label(WINDOW, anchor=tk.CENTER, text=" - Song Name: will be based off title metadata")
        widget_list.append([{"widget":label,"columnspan":90}]) 
        label = ttk.Label(WINDOW, anchor=tk.CENTER, text=" - Song Number: artist alphabetical order, then OG number metadata")
        widget_list.append([{"widget":label,"columnspan":90}])     
        label = ttk.Label(WINDOW, anchor=tk.CENTER, text=" - Title: unchanged")
        widget_list.append([{"widget":label,"columnspan":90}])  
        label = ttk.Label(WINDOW, anchor=tk.CENTER, text=" - Artists: unchanged")
        widget_list.append([{"widget":label,"columnspan":90}])  
        label = ttk.Label(WINDOW, anchor=tk.CENTER, text=" - Album: input name")
        widget_list.append([{"widget":label,"columnspan":90}])  
    
    #button
    button = ttk.Button(WINDOW, text="Toggle Info", command=lambda:switch_info(WINDOW, widget_list, data))
    widget_list.append([{"widget":button,"columnspan":1}]) 
    
    #line
    line = ttk.Label(
        WINDOW,
        anchor=tk.E,
        text="-------------------------------------"
    )
    widget_list.append([{"widget":line,"columnspan":50}]) 
    
    #generate forward / backward buttons
    back_button = ttk.Button(
        WINDOW,
        text="Exit",
        command=WINDOW.destroy
    )
    front_button = ttk.Button(
        WINDOW,
        text="-->",
        command=lambda: next_page(WINDOW, widget_list, data)
    )
    widget_list.append([{"widget":back_button}, 
                        {"widget":front_button}])

    #place everything
    tkh.place_widgets(WINDOW, widget_list)

## THE DISPLAY OF THE GUI ##



