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

    #load data based on album / playlist
    if data["preset"] == "playlist":
        data["number"] = "Alphabetical"
        data["album"] = "Input"
        data["artist"] = "None"
        data["track_name"] = "None"
        data["album_art"] = "None"
        data["genre"] = "None"
        data["file_name"] = "Number + Name"
        data["disc"] = ("selected",)
    elif data["preset"] == "album":
        data["number"] = "File Name"
        data["album"] = "Input"
        data["artist"] = "Input"
        data["track_name"] = "File Name"
        data["album_art"] = "Jpg Path"
        data["genre"] = "None"
        data["file_name"] = "None"  
        data["disc"] = ()  
    elif data["preset"] == "reset":
        data["number"] = "None"
        data["album"] = "None"
        data["artist"] = "None"
        data["track_name"] = "None"
        data["album_art"] = "None"
        data["genre"] = "None"
        data["file_name"] = "None"  
        data["disc"] = ()    

    #reset this page
    tkh.destroy(widget_list)

    #setup next page
    gui_start(WINDOW, data)

def update_page(WINDOW, widget_list, data):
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
    label = ttk.Label(WINDOW, anchor=tk.CENTER, text="*folder must only have jpgs and music files")
    widget_list.append([{"widget":label,"columnspan":3}])    


    ## presets
    #line
    line = ttk.Label(
        WINDOW,
        anchor=tk.E,
        text="-------------------------------------"
    )
    widget_list.append([{"widget":line,"columnspan":5}])


    title = ttk.Label(
        WINDOW,
        anchor=tk.E,
        text="Presets: ",
        font=("Helvetica","12","bold")
    )
    widget_list.append([{"widget":title,"columnspan":5}])
    
    button_var = tk.StringVar(WINDOW, data["preset"])
    var1["test"] = button_var

    #Creates a reset preset
    button1 = ttk.Radiobutton(text="Reset Preset: ", variable = button_var, value = "reset", command=lambda:switch_alb_play(WINDOW, widget_list, data))
    widget_list.append([{"widget":button1,"name":"preset","button_var":button_var}])
    
    #Creates a playlist
    button1 = ttk.Radiobutton(text="Create a playlist: ", variable = button_var, value = "playlist", command=lambda:switch_alb_play(WINDOW, widget_list, data))
    widget_list.append([{"widget":button1,"name":"preset","button_var":button_var}])

    #Creates an album
    button1 = ttk.Radiobutton(text="Create an album: ", variable = button_var, value = "album", command=lambda:switch_alb_play(WINDOW, widget_list, data))
    widget_list.append([{"widget":button1,"name":"preset","button_var":button_var}])

    ## Each specific thing
    #line
    line = ttk.Label(
        WINDOW,
        anchor=tk.E,
        text="-------------------------------------"
    )
    widget_list.append([{"widget":line,"columnspan":50}]) 
    
    title = ttk.Label(
        WINDOW,
        anchor=tk.E,
        text="Each Value: ",
        font=("Helvetica","12","bold")
    )
    widget_list.append([{"widget":title,"columnspan":5}])

    #Track Number
    title = ttk.Label(WINDOW, anchor=tk.E, text="Track Number: ")
    combo = ttk.Combobox(textvariable=tk.StringVar(WINDOW))
    combo['values'] = ("None","Random","Alphabetical","File Name")
    combo.set(data["number"])
    widget_list.append([{"widget":title,"columnspan":1},{"widget":combo,"columnspan":1,"name":"number"}])
    
    #Album
    title = ttk.Label(WINDOW, anchor=tk.E, text="Album: ")
    combo = ttk.Combobox(textvariable=tk.StringVar(WINDOW))
    combo['values'] = ("None","Input")
    combo.set(data["album"])
    widget_list.append([{"widget":title,"columnspan":1},{"widget":combo,"columnspan":1,"name":"album"}])

    #Artist
    title = ttk.Label(WINDOW, anchor=tk.E, text="Artist: ")
    combo = ttk.Combobox(textvariable=tk.StringVar(WINDOW))
    combo['values'] = ("None","Input")
    combo.set(data["artist"])
    widget_list.append([{"widget":title,"columnspan":1},{"widget":combo,"columnspan":1,"name":"artist"}])

    #Track Name
    title = ttk.Label(WINDOW, anchor=tk.E, text="Name (metadata): ")
    combo = ttk.Combobox(textvariable=tk.StringVar(WINDOW))
    combo['values'] = ("None","File Name")
    combo.set(data["track_name"])
    widget_list.append([{"widget":title,"columnspan":1},{"widget":combo,"columnspan":1,"name":"track_name"}])

    #Album Art
    title = ttk.Label(WINDOW, anchor=tk.E, text="Album Art: ")
    combo = ttk.Combobox(textvariable=tk.StringVar(WINDOW))
    combo['values'] = ("None","Jpg Path")
    combo.set(data["album_art"])
    widget_list.append([{"widget":title,"columnspan":1},{"widget":combo,"columnspan":1,"name":"album_art"}])

    #Genre
    title = ttk.Label(WINDOW, anchor=tk.E, text="Genre: ")
    combo = ttk.Combobox(textvariable=tk.StringVar(WINDOW))
    combo['values'] = ("None","Input")
    combo.set(data["genre"])
    widget_list.append([{"widget":title,"columnspan":1},{"widget":combo,"columnspan":1,"name":"genre"}])

    #File Name
    title = ttk.Label(WINDOW, anchor=tk.E, text="File Name: ")
    combo = ttk.Combobox(textvariable=tk.StringVar(WINDOW))
    combo['values'] = ("None","Number + Name")
    combo.set(data["file_name"])
    widget_list.append([{"widget":title,"columnspan":1},{"widget":combo,"columnspan":1,"name":"file_name"}])

    #Reset disc numbers
    if len(data["disc"]) > 0:
        check_var = tk.IntVar(WINDOW, value="1") #sets up the button var
    else:
        check_var = tk.IntVar(WINDOW, value="0")
    var1["test2"] = check_var
    
    gr_button = ttk.Checkbutton(WINDOW, text="Reset disc numbers", #creates widget
                            variable=check_var) 
    
    widget_list.append([{"widget":gr_button,"name":"disc"}])

    #update button
    button = ttk.Button(WINDOW, text="Update", command=lambda:update_page(WINDOW, widget_list, data))
    widget_list.append([{"widget":button,"columnspan":1}]) 

    ## Get Data
    #line
    if data["album"] != "None" or data["artist"] != "None" or (data["number"] == "File Name" or data["track_name"] == "File Name") or data["album_art"] != "None":
        line = ttk.Label(
            WINDOW,
            anchor=tk.E,
            text="-------------------------------------"
        )
        widget_list.append([{"widget":line,"columnspan":50}]) 

        title = ttk.Label(
            WINDOW,
            anchor=tk.E,
            text="Inputted Values: ",
            font=("Helvetica","12","bold")
        )
        widget_list.append([{"widget":title,"columnspan":5}])
    
    #Album
    if data["album"] != "None":
        label = ttk.Label(WINDOW, anchor=tk.CENTER, text="Album Name: ")
        entry = ttk.Entry(WINDOW, text = 'input_album')
        widget_list.append([{"widget":label,"columnspan":1}, {"widget":entry,"columnspan":1,"name":"input_album"}]) 

    #Artist
    if data["artist"] != "None":
        label = ttk.Label(WINDOW, anchor=tk.CENTER, text="Artist Name: ")
        entry = ttk.Entry(WINDOW, text = 'input_artist')
        widget_list.append([{"widget":label,"columnspan":1}, {"widget":entry,"columnspan":1,"name":"input_artist"}])  

    #Album Art   
    if data["album_art"] != "None":
        label = ttk.Label(WINDOW, anchor=tk.CENTER, text="Art Path: ")
        entry = ttk.Entry(WINDOW, text = 'input_art')
        widget_list.append([{"widget":label,"columnspan":1}, {"widget":entry,"columnspan":1,"name":"input_art"}])  

    #Genre  
    if data["genre"] != "None":
        label = ttk.Label(WINDOW, anchor=tk.CENTER, text="Genre: ")
        entry = ttk.Entry(WINDOW, text = 'input_genre')
        widget_list.append([{"widget":label,"columnspan":1}, {"widget":entry,"columnspan":1,"name":"input_genre"}])  

    #What each song's file name should be
    if data["number"] == "File Name" or data["track_name"] == "File Name":
        label = ttk.Label(WINDOW, anchor=tk.CENTER, text="*Song file names must have '[number] [title]' format. (Ex: '26 Dead Ringer')")
        widget_list.append([{"widget":label,"columnspan":90}])  
        label = ttk.Label(WINDOW, anchor=tk.CENTER, text="*If you want disc have '[disc]-[number] [title]'")
        widget_list.append([{"widget":label,"columnspan":90}])  

    ## Buttons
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



