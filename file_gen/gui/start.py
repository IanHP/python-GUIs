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
        text="File Generator",
        font=("Helvetica","16","bold")
    )
    widget_list.append([{"widget":title,"columnspan":5}])
    
    ##folder location
    label = ttk.Label(WINDOW, anchor=tk.CENTER, text="Folder Path: ")
    entry = ttk.Entry(WINDOW, text = 'file_path', width=40)
    
    widget_list.append([{"widget":label,"columnspan":1}, {"widget":entry,"columnspan":1,"name":"file_path"}])   
    
    label = ttk.Label(WINDOW, anchor=tk.CENTER, text="  *have the path end with a \\")
    widget_list.append([{"widget":label,"columnspan":2}])
    
    ##command insert
    label = ttk.Label(WINDOW, anchor=tk.CENTER, text="File Data: ")
    entry = tk.Text(WINDOW, width=60, height = 5)
    
    widget_list.append([{"widget":label,"columnspan":1}, {"widget":entry,"columnspan":1,"name":"file_data"}])  

    label = ttk.Label(WINDOW, anchor=tk.CENTER, text="  *use $n$ for where you want numbers to be located")
    widget_list.append([{"widget":label,"columnspan":2}])

    #starting and ending numbers
    label = ttk.Label(WINDOW, anchor=tk.CENTER, text="Start Num: ")
    entry = ttk.Entry(WINDOW, text = 'start', width=10) 
    widget_list.append([{"widget":label,"columnspan":1}, {"widget":entry,"columnspan":1,"name":"start_num"}])  


    label = ttk.Label(WINDOW, anchor=tk.CENTER, text="End Num: ")
    entry = ttk.Entry(WINDOW, text = 'end', width=10) 
    widget_list.append([{"widget":label,"columnspan":1}, {"widget":entry,"columnspan":1,"name":"end_num"}])  

     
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



