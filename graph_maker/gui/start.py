import tkinter as tk
import tkinter.ttk as ttk
import numpy as np
import tkinter_help as tkh

from gui.plots import * 
from program.plot_num import *

## LIST OF FUNCTIONS USED IN THIS GUI ##
def next_page(WINDOW, widget_list, data):

    #save all of the data
    data = tkh.save_data(widget_list, data)

    #reset this page
    tkh.destroy(widget_list)

    #setup data for next plot
    data["graph_num"] = plot_num(data)
    data["graph_num_max"] = data["graph_num"]

    graph_index = data["graph_num_max"] - data["graph_num"]
    data["graphs"].append({})
    data["graphs"][graph_index] = {
           "annotation_text":"",
            "annotation_xy":"",
            "annotation_arrow":(),
            "annotation_arrow_xy":"",
            "x_limits":"",
            "y_limits":"",
            "x_label":"",
            "y_label":"",
            "title":"",
            "minor_ticks":(),
            "tick_size":"",
            "legend":()
    } 

    #setup next page
    gui_plots(WINDOW, data)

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
    label = ttk.Label(WINDOW, anchor=tk.CENTER, text="Figure Settings",font=("Helvetica","12","bold"))
    widget_list.append([{"widget":label,"columnspan":1}])

    #width / height of frame
    widget_list.append([])
    
    label = ttk.Label(WINDOW, anchor=tk.CENTER, text="              Width: ")
    entry = ttk.Entry(WINDOW, text = 'fig_width', width=5)
    entry.delete(0, tk.END)
    entry.insert(0,data["fig_width"])
    widget_list[-1].append({"widget":label,"columnspan":1})
    widget_list[-1].append({"widget":entry,"columnspan":1,"name":"fig_width"}) 

    label = ttk.Label(WINDOW, anchor=tk.CENTER, text="Height: ")
    entry = ttk.Entry(WINDOW, text = 'fig_height', width=5)
    entry.delete(0, tk.END)
    entry.insert(0,data["fig_height"])
    widget_list[-1].append({"widget":label,"columnspan":1})
    widget_list[-1].append({"widget":entry,"columnspan":1,"name":"fig_height"}) 
    
    #Select type of figure
    button_var = tk.StringVar(WINDOW, data["fig_type"])
    var1["test1"] = button_var

    button = ttk.Radiobutton(text="Single Graph", variable = button_var, value = "single", command=lambda:update_page(WINDOW, widget_list, data))
    widget_list.append([{"widget":button,"name":"fig_type","button_var":button_var}])

    button = ttk.Radiobutton(text="Simple Multiple Graphs", variable = button_var, value = "multiple", command=lambda:update_page(WINDOW, widget_list, data))
    widget_list.append([{"widget":button,"name":"fig_type","button_var":button_var,"columnspan":2}])

    button = ttk.Radiobutton(text="Mosaic Graphs", variable = button_var, value = "mosaic", command=lambda:update_page(WINDOW, widget_list, data))
    widget_list.append([{"widget":button,"name":"fig_type","button_var":button_var}])

    #If multiple
    if data["fig_type"] == "multiple":
        widget_list.append([])
        
        label = ttk.Label(WINDOW, anchor=tk.CENTER, text="              Row #: ")
        entry = ttk.Entry(WINDOW, text = 'row_c', width=3)
        widget_list[-1].append({"widget":label,"columnspan":1})
        widget_list[-1].append({"widget":entry,"columnspan":1,"name":"row_c"}) 

        label = ttk.Label(WINDOW, anchor=tk.CENTER, text="Column #: ")
        entry = ttk.Entry(WINDOW, text = 'column_c', width=3)
        widget_list[-1].append({"widget":label,"columnspan":1})
        widget_list[-1].append({"widget":entry,"columnspan":1,"name":"column_c"}) 
    
    #If mosaic
    if data["fig_type"] == "mosaic":
        label = ttk.Label(WINDOW, anchor=tk.CENTER, text="Make sure a cube. Make sure each graph is a rectangle.")
        widget_list.append([{"widget":label,"columnspan":3}])

        label = ttk.Label(WINDOW, anchor=tk.CENTER, text="Use a different symbol for each different graph.")
        widget_list.append([{"widget":label,"columnspan":3}])

        text = tk.Text(WINDOW, height=5, width = 52)
        widget_list.append([{"widget":text,"name":"mosaic","columnspan":10}])

    #If save and/or show
    #widget_list.append([])
    if len(data["fig_save"]) > 0:
        check_var = tk.IntVar(WINDOW, value="1") #sets up the button var
    else:
        check_var = tk.IntVar(WINDOW, value="0")
    var1["test2"] = check_var
    button = ttk.Checkbutton(WINDOW, text="Save Figure", variable=check_var)
    widget_list.append([{"widget":button,"name":"fig_save"}])

    if len(data["fig_show"]) > 0:
        check_var = tk.IntVar(WINDOW, value="1") #sets up the button var
    else:
        check_var = tk.IntVar(WINDOW, value="0")
    var1["test3"] = check_var
    button = ttk.Checkbutton(WINDOW, text="Show Figure", variable=check_var)
    widget_list.append([{"widget":button,"name":"fig_show"}])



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



