import tkinter as tk
import tkinter.ttk as ttk
import numpy as np
import tkinter_help as tkh

from program.start import * 

## LIST OF FUNCTIONS USED IN THIS GUI ##
def next_page(WINDOW, widget_list, data):

    #save all of the data
    graph_index = data["graph_num_max"] - data["graph_num"]
    data["graphs"][graph_index] = tkh.save_data(widget_list, data)
    data["graph_num"] -= 1

    #reset this page
    tkh.destroy(widget_list)

    #setup next page
    if data["graph_num"] > 0: 
        graph_index = data["graph_num_max"] - data["graph_num"]
        data["graphs"].append({})
        data["graphs"][graph_index] = {
            "annotation_text":"",
            "annotation_xy":"",
            "annotation_arrow":(),
            "annotation_arrow_xy":""

        } 
        gui_plots(WINDOW, data)
    else:
        program_start(WINDOW, data)

def update_page(WINDOW, widget_list, data):

    #save all of the data
    graph_index = data["graph_num_max"] - data["graph_num"]
    data["graphs"][graph_index] = tkh.save_data(widget_list, data["graphs"][graph_index])

    #reset this page
    tkh.destroy(widget_list)

    #setup next page
    gui_plots(WINDOW, data)

## LIST OF FUNCTIONS USED IN THIS GUI ##


## THE DISPLAY OF THE GUI ##
#here so that the IntVars load correctly :/
var1 = {}

def gui_plots(WINDOW, data):
    """The second frame of the GUI
    """
    #as this will be run many times for different graphs, each one is stored as an index in a list
    graph_max = data["graph_num_max"]
    graph_index = graph_max - data["graph_num"]
    dat2 = data["graphs"][graph_index] #this holds all data referenced in this section

    
    #setup up main variables
    widget_list = [] #list of every widget. 1d = each row. 2d = each widget
    
    #title at the top
    title = ttk.Label(
        WINDOW,
        anchor=tk.E,
        text="Graph Generator",
        font=("Helvetica","16","bold")
    )
    widget_list.append([{"widget":title,"columnspan":5}])
    
    #line
    line = ttk.Label(
        WINDOW,
        anchor=tk.E,
        text="-------------------------------------"
    )
    widget_list.append([{"widget":line,"columnspan":50}]) 


    #Graph Section
    label = ttk.Label(WINDOW, anchor=tk.CENTER, text=f"Graph {graph_index+1}/{graph_max+1} Settings",font=("Helvetica","12","bold"))
    widget_list.append([{"widget":label,"columnspan":1}])

    ##annotations
    #Text Entry
    label = ttk.Label(WINDOW, anchor=tk.CENTER, text="Annotation: ")
    entry = ttk.Entry(WINDOW, text = 'annotation_text')
    widget_list.append([{"widget":label,"columnspan":1},{"widget":entry,"columnspan":1,"name":"annotation_text"}])

    #Text Location Entry
    label = ttk.Label(WINDOW, anchor=tk.CENTER, text="Location (x,y): ")
    entry = ttk.Entry(WINDOW, text = 'annotation_xy')
    widget_list.append([{"widget":label,"columnspan":1},{"widget":entry,"columnspan":1,"name":"annotation_xy"}])

    #If Arrow Shown
    if 'selected' in dat2["annotation_arrow"]:
        check_var = tk.IntVar(WINDOW, value="1") #sets up the button var
    else:
        check_var = tk.IntVar(WINDOW, value="0")
    var1["test2"] = check_var
    button = ttk.Checkbutton(WINDOW, text="Arrow", variable=check_var, command=lambda:update_page(WINDOW, widget_list, data))

    #If shown, location of arrow
    if 'selected' in dat2["annotation_arrow"]:
        label = ttk.Label(WINDOW, anchor=tk.CENTER, text="Points (x,y): ")
        entry = ttk.Entry(WINDOW, text = 'annotation_arrow_xy')
        widget_list.append([{"widget":button,"name":"annotation_arrow"},{"widget":label},{"widget":entry,"name":"annotation_arrow_xy"}])
    else:
        widget_list.append([{"widget":button,"name":"annotation_arrow"}])

    #xaxis / yaxis limit

    #xaxis / yaxis label

    #title label

    #tick stuff
    
    #legend

    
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



