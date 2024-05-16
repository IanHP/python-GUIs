import tkinter as tk
import tkinter.ttk as ttk
import numpy as np
import tkinter_help as tkh

from program.start import * 

## LIST OF FUNCTIONS USED IN THIS GUI ##
def setup_plots(WINDOW, data):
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
        "legend":(),
        "data_num":"1",
        "datas":[]
    }     
    gui_plots(WINDOW, data)

def plots_next_page(WINDOW, widget_list, data):

    #save all of the data
    graph_index = data["graph_num_max"] - data["graph_num"]
    data["graphs"][graph_index] = tkh.save_data(widget_list, data["graphs"][graph_index])

    #reset this page
    tkh.destroy(widget_list)

    #setup next page
    data["graphs"][graph_index]["data_num"] = int(data["graphs"][graph_index]["data_num"])
    data["graphs"][graph_index]["data_num_max"] = data["graphs"][graph_index]["data_num"]
    
    setup_data(WINDOW, data)

def plots_update_page(WINDOW, widget_list, data):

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
    label = ttk.Label(WINDOW, anchor=tk.CENTER, text=f"Graph {graph_index+1}/{graph_max} Settings",font=("Helvetica","12","bold"))
    widget_list.append([{"widget":label,"columnspan":2}])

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
    var1["test1"] = check_var
    button = ttk.Checkbutton(WINDOW, text="Arrow", variable=check_var, command=lambda:plots_update_page(WINDOW, widget_list, data))

    #If shown, location of arrow
    if 'selected' in dat2["annotation_arrow"]:
        label = ttk.Label(WINDOW, anchor=tk.CENTER, text="Points (x,y): ")
        entry = ttk.Entry(WINDOW, text = 'annotation_arrow_xy')
        widget_list.append([{"widget":button,"name":"annotation_arrow"},{"widget":label},{"widget":entry,"name":"annotation_arrow_xy"}])
    else:
        widget_list.append([{"widget":button,"name":"annotation_arrow"}])
    
    label = ttk.Label(WINDOW, anchor=tk.CENTER, text=" ")
    widget_list.append([{"widget":label,"columnspan":1}])
 

    #xaxis / yaxis limit
    label = ttk.Label(WINDOW, anchor=tk.CENTER, text="X min,max: ")
    entry = ttk.Entry(WINDOW, text = 'x_limits')
    widget_list.append([{"widget":label,"columnspan":1},{"widget":entry,"columnspan":1,"name":"x_limits"}])

    label = ttk.Label(WINDOW, anchor=tk.CENTER, text="Y min,max: ")
    entry = ttk.Entry(WINDOW, text = 'y_limits')
    widget_list.append([{"widget":label,"columnspan":1},{"widget":entry,"columnspan":1,"name":"y_limits"}]) 

    #xaxis / yaxis label
    label = ttk.Label(WINDOW, anchor=tk.CENTER, text="X label: ")
    entry = ttk.Entry(WINDOW, text = 'x_label')
    widget_list.append([{"widget":label,"columnspan":1},{"widget":entry,"columnspan":1,"name":"x_label"}])

    label = ttk.Label(WINDOW, anchor=tk.CENTER, text="Y label: ")
    entry = ttk.Entry(WINDOW, text = 'y_label')
    widget_list.append([{"widget":label,"columnspan":1},{"widget":entry,"columnspan":1,"name":"y_label"}])

    #title label
    label = ttk.Label(WINDOW, anchor=tk.CENTER, text="Title: ")
    entry = ttk.Entry(WINDOW, text = 'title')
    widget_list.append([{"widget":label,"columnspan":1},{"widget":entry,"columnspan":1,"name":"title"}])

    
    #tick stuff
    if 'selected' in dat2["minor_ticks"]:
        check_var = tk.IntVar(WINDOW, value="1") #sets up the button var
    else:
        check_var = tk.IntVar(WINDOW, value="0")
    var1["test2"] = check_var
    button = ttk.Checkbutton(WINDOW, text="Minor Ticks", variable=check_var, command=lambda:plots_update_page(WINDOW, widget_list, data))
    widget_list.append([{"widget":button,"name":"minor_ticks"}])
    
    label = ttk.Label(WINDOW, anchor=tk.CENTER, text="Tick text size: ")
    entry = ttk.Entry(WINDOW, text = 'tick_size')
    widget_list.append([{"widget":label,"columnspan":1},{"widget":entry,"columnspan":1,"name":"tick_size"}])

    
    #legend
    if 'selected' in dat2["legend"]:
        check_var = tk.IntVar(WINDOW, value="1") #sets up the button var
    else:
        check_var = tk.IntVar(WINDOW, value="0")
    var1["test3"] = check_var
    button = ttk.Checkbutton(WINDOW, text="Legend", variable=check_var, command=lambda:plots_update_page(WINDOW, widget_list, data))
    widget_list.append([{"widget":button,"name":"legend"}])

    
    #number of data
    label = ttk.Label(WINDOW, anchor=tk.CENTER, text="# of data: ")
    entry = ttk.Entry(WINDOW, text = 'data_num')
    entry.delete(0, tk.END)
    entry.insert(0,dat2["data_num"])
    widget_list.append([{"widget":label,"columnspan":1},{"widget":entry,"columnspan":1,"name":"data_num"}])

    #generate forward / backward buttons
    back_button = ttk.Button(
        WINDOW,
        text="Exit",
        command=WINDOW.destroy
    )
    front_button = ttk.Button(
        WINDOW,
        text="-->",
        command=lambda: plots_next_page(WINDOW, widget_list, data)
    )
    widget_list.append([{"widget":back_button}, 
                        {"widget":front_button}])

    #place everything
    tkh.place_widgets(WINDOW, widget_list)

## THE DISPLAY OF THE GUI ##












"""================THE DATA PORTION================"""

## LIST OF FUNCTIONS USED IN THIS GUI ##
def setup_data(WINDOW, data):
    graph_index = data["graph_num_max"] - data["graph_num"]
    data_index = data["graphs"][graph_index]["data_num_max"] - data["graphs"][graph_index]["data_num"]
    data["graphs"][graph_index]["datas"].append({})
    data["graphs"][graph_index]["datas"][data_index] = {
        "plot_type":"plot",
        "x_file":"",
        "y_file":"",
        "line_color":"",
        "line_style":"solid",
        "marker_style":"none",
        "marker_size":"",
        "bar_num":"10"

    }

    gui_data(WINDOW, data)

def data_next_page(WINDOW, widget_list, data):

    #save all of the data
    graph_index = data["graph_num_max"] - data["graph_num"]
    data_index = data["graphs"][graph_index]["data_num_max"] - data["graphs"][graph_index]["data_num"]
    data["graphs"][graph_index]["datas"][data_index] = tkh.save_data(widget_list, data["graphs"][graph_index]["datas"][data_index])
    data["graphs"][graph_index]["data_num"] -= 1

    #reset this page
    tkh.destroy(widget_list)

    #setup next page
    if data["graphs"][graph_index]["data_num"] > 0:
        setup_data(WINDOW, data)
    
    elif data["graphs"][graph_index]["data_num"] <= 0 and data["graph_num"] > 1: 
        data["graph_num"] -= 1
        setup_plots(WINDOW, data)

    elif data["graphs"][graph_index]["data_num"] <= 0 and data["graph_num"] <= 1:
        program_start(WINDOW, data)

def data_update_page(WINDOW, widget_list, data):

    #save all of the data
    graph_index = data["graph_num_max"] - data["graph_num"]
    data_index = data["graphs"][graph_index]["data_num_max"] - data["graphs"][graph_index]["data_num"]
    data["graphs"][graph_index]["datas"][data_index] = tkh.save_data(widget_list, data["graphs"][graph_index]["datas"][data_index])

    #reset this page
    tkh.destroy(widget_list)

    #setup next page
    gui_data(WINDOW, data)


## LIST OF FUNCTIONS USED IN THIS GUI ##


def gui_data(WINDOW, data):
    """The second frame of the GUI
    """
    #as this will be run many times for different graphs, each one is stored as an index in a list. Add on top the data list AHHHHH
    graph_max = data["graph_num_max"]
    graph_index = graph_max - data["graph_num"]

    data_max = data["graphs"][graph_index]["data_num_max"]
    data_index = data_max - data["graphs"][graph_index]["data_num"]
    
    dat2 = data["graphs"][graph_index]["datas"][data_index] #this holds all data referenced in this section

    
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

    #Data Section
    label = ttk.Label(WINDOW, anchor=tk.CENTER, text=f"Data {data_index+1}/{data_max} Settings",font=("Helvetica","12","bold"))
    widget_list.append([{"widget":label,"columnspan":2}])


    #type of data
    button_var = tk.StringVar(WINDOW, dat2["plot_type"])
    var1["test10"] = button_var

    #Creates a reset preset
    button1 = ttk.Radiobutton(text="Plot (line): ", variable = button_var, value = "plot", command=lambda:data_update_page(WINDOW, widget_list, data))
    widget_list.append([{"widget":button1,"name":"plot_type","button_var":button_var}])
    
    #Creates a playlist
    button1 = ttk.Radiobutton(text="Scatter: ", variable = button_var, value = "scatter", command=lambda:data_update_page(WINDOW, widget_list, data))
    widget_list.append([{"widget":button1,"name":"plot_type","button_var":button_var}])

    #Creates an album
    button1 = ttk.Radiobutton(text="Histogram: ", variable = button_var, value = "bar", command=lambda:data_update_page(WINDOW, widget_list, data))
    widget_list.append([{"widget":button1,"name":"plot_type","button_var":button_var}])


    #x and y data
    label = ttk.Label(WINDOW, anchor=tk.CENTER, text="Note: file addresses can have \" ")
    widget_list.append([{"widget":label,"columnspan":2}])

    label = ttk.Label(WINDOW, anchor=tk.CENTER, text="X data file: ")
    entry = ttk.Entry(WINDOW, text = 'x_file')
    widget_list.append([{"widget":label,"columnspan":1},{"widget":entry,"columnspan":1,"name":"x_file"}])

    if dat2["plot_type"] != "bar":
        label = ttk.Label(WINDOW, anchor=tk.CENTER, text="Y data file: ")
        entry = ttk.Entry(WINDOW, text = 'y_file')
        widget_list.append([{"widget":label,"columnspan":1},{"widget":entry,"columnspan":1,"name":"y_file"}])


    #plot data
    if dat2["plot_type"] == "plot":
        
        label = ttk.Label(WINDOW, anchor=tk.CENTER, text="")
        widget_list.append([{"widget":label,"columnspan":1}])
        label = ttk.Label(WINDOW, anchor=tk.CENTER, text="Line Settings")
        widget_list.append([{"widget":label,"columnspan":1}])

        #color
        label = ttk.Label(WINDOW, anchor=tk.CENTER, text="Line color: ")
        entry = ttk.Entry(WINDOW, text = 'line_color')
        widget_list.append([{"widget":label,"columnspan":1},{"widget":entry,"columnspan":1,"name":"line_color"}])

        #line style
        title = ttk.Label(WINDOW, anchor=tk.E, text="Line Style: ")
        combo = ttk.Combobox(textvariable=tk.StringVar(WINDOW))
        combo['values'] = ("solid","dashed","dashdot","dotted")
        combo.set(dat2["line_style"])
        widget_list.append([{"widget":title,"columnspan":1},{"widget":combo,"columnspan":1,"name":"line_style"}])

        #marker style
        title = ttk.Label(WINDOW, anchor=tk.E, text="Markers: ")
        combo = ttk.Combobox(textvariable=tk.StringVar(WINDOW))
        combo['values'] = ("none","point","circle","triangle down","octagon","square","star")
        combo.set(dat2["marker_style"])
        widget_list.append([{"widget":title,"columnspan":1},{"widget":combo,"columnspan":1,"name":"marker_style"}])
    
    elif dat2["plot_type"] == "scatter":
        
        label = ttk.Label(WINDOW, anchor=tk.CENTER, text="")
        widget_list.append([{"widget":label,"columnspan":1}])
        label = ttk.Label(WINDOW, anchor=tk.CENTER, text="Scatter Settings")
        widget_list.append([{"widget":label,"columnspan":1}])
        
        #color array
        label = ttk.Label(WINDOW, anchor=tk.CENTER, text="Color (hex or array): ")
        entry = ttk.Entry(WINDOW, text = 'line_color')
        widget_list.append([{"widget":label,"columnspan":1},{"widget":entry,"columnspan":1,"name":"line_color"}])
    
        #marker style
        title = ttk.Label(WINDOW, anchor=tk.E, text="Markers: ")
        combo = ttk.Combobox(textvariable=tk.StringVar(WINDOW))
        combo['values'] = ("none","point","circle","triangle down","octagon","square","star")
        combo.set(dat2["marker_style"])
        widget_list.append([{"widget":title,"columnspan":1},{"widget":combo,"columnspan":1,"name":"marker_style"}])
        
        #size array
        label = ttk.Label(WINDOW, anchor=tk.CENTER, text="Marker Size: ")
        entry = ttk.Entry(WINDOW, text = 'marker_size')
        widget_list.append([{"widget":label,"columnspan":1},{"widget":entry,"columnspan":1,"name":"marker_size"}])

    elif dat2["plot_type"] == "bar":
        
        label = ttk.Label(WINDOW, anchor=tk.CENTER, text="")
        widget_list.append([{"widget":label,"columnspan":1}])
        label = ttk.Label(WINDOW, anchor=tk.CENTER, text="Histogram Settings")
        widget_list.append([{"widget":label,"columnspan":1}])
        
        #number of bars
        label = ttk.Label(WINDOW, anchor=tk.CENTER, text="Number of Bars: ")
        entry = ttk.Entry(WINDOW, text = 'bar_num')
        entry.delete(0, tk.END)
        entry.insert(0,dat2["bar_num"])
        widget_list.append([{"widget":label,"columnspan":1},{"widget":entry,"columnspan":1,"name":"bar_num"}])
        
        #color
        label = ttk.Label(WINDOW, anchor=tk.CENTER, text="Color: ")
        entry = ttk.Entry(WINDOW, text = 'line_color')
        widget_list.append([{"widget":label,"columnspan":1},{"widget":entry,"columnspan":1,"name":"line_color"}])

    #generate forward / backward buttons
    back_button = ttk.Button(
        WINDOW,
        text="Exit",
        command=WINDOW.destroy
    )
    front_button = ttk.Button(
        WINDOW,
        text="-->",
        command=lambda: data_next_page(WINDOW, widget_list, data)
    )
    widget_list.append([{"widget":back_button}, 
                        {"widget":front_button}])

    #place everything
    tkh.place_widgets(WINDOW, widget_list)