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
        data["graphs"].append({})
        gui_plots(WINDOW, data)
    else:
        program_start(WINDOW, data)


## LIST OF FUNCTIONS USED IN THIS GUI ##


## THE DISPLAY OF THE GUI ##
#here so that the IntVars load correctly :/
var1 = {}

def gui_plots(WINDOW, data):
    """The second frame of the GUI
    """
    #as this will be run many times for different graphs, each one is stored as an index in a list
    graph_index = data["graph_num_max"] - data["graph_num"]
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


    #Figure Section
    label = ttk.Label(WINDOW, anchor=tk.CENTER, text=f"Graph {graph_index+1} Settings",font=("Helvetica","12","bold"))
    widget_list.append([{"widget":label,"columnspan":1}])
    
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



