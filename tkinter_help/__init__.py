#import os
#import importlib
import tkinter as tk
import tkinter.ttk as ttk

"""# Get the directory of the current __init__.py file
current_directory = os.path.dirname(__file__)

# Iterate through all files in the current_directory
for filename in os.listdir(current_directory):
    # Check if the file is a Python file (ends with .py) and is not the current __init__.py
    if filename.endswith(".py") and not filename.startswith("__init__"):
        # Remove the .py extension from the filename to get the module name
        module_name = filename[:-3]

        # Import the module using importlib.import_module and add it to the globals dictionary
        module = importlib.import_module(f".{module_name}", package=__name__)
        globals().update({n: getattr(module, n) for n in module.__all__} if hasattr(module, '__all__') else {k: v for k, v in module.__dict__.items() if not k.startswith('_')})"""

def save_data(widget_list, data):
    """Will take the widgets in widget_list, and save it's data to the data dictionary

    Args:
        widget_list (list): dim1 = each line, dim2 = each widget. Each widget has attributes
            - "name" = name of that variable. The key's name in the data dictionary.
            - "widget" = the widget object
        data (dictionary): a dictionary that the data from the widgets should be inserted into

    Returns:
        dictionary: a dictionary that holds all data from imported data variable, and the widget_list widgets
    """
    
    for row in widget_list:
        for widget in row:
            if "name" in widget.keys():
                if isinstance(widget["widget"], ttk.Checkbutton):
                    data[widget["name"]] = widget["widget"].state()
                elif isinstance(widget["widget"], ttk.Entry):
                    data[widget["name"]] = widget["widget"].get()
                elif isinstance(widget["widget"], ttk.Radiobutton):
                    data[widget["name"]] = widget["button_var"].get()
                elif isinstance(widget["widget"], tk.Text):
                    data[widget["name"]] = widget["widget"].get(1.0, tk.END)
            
    return data


def place_widgets(WINDOW, widget_list):
    """Places all of the widgets in widget_list onto the frame. Will raise an exception if the widget_list syntax is wrong

    Args:
        widget_list (list): dim1 = each line, dim2 = each widget. Each widget has attributes.
            - "widget": the widget object
            - "rowspan"/"columnspan": the number of columns that widget will take up.
    """

    #detects erors
    if isinstance(widget_list, list):
        if len(widget_list) > 0:
            for row_index,row in enumerate(widget_list):
                if isinstance(row, list):
                    if len(row) > 0:  
                        for column_index,column in enumerate(row):
                            if isinstance(column, dict):
                                if "widget" in column.keys():
                                    pass
                                else:
                                    raise Exception(f"widget in row {row_index} and column {column_index} in widget list must include a key called 'widget'")
                            else:
                                raise Exception(f"widget in row {row_index} and column {column_index} in widget list must be a dictionary")
                    else:
                        raise Exception(f"row {row_index} in widget list must have at least 1 entry")
                else:
                    raise Exception(f"row {row_index} in widget list must be a list")
        else:
            raise Exception("Widget list var must have at least 1 entry")
    else:
        raise Exception("Widget List var must be a list")

    #places widgets
    for row_index,row in enumerate(widget_list):
        for column_index,widget in enumerate(row):
            rowspan = 1
            columnspan = 1
            if "rowspan" in widget.keys():
                rowspan = widget["rowspan"]
            if "columnspan" in widget.keys():
                columnspan =  widget["columnspan"]

            widget["widget"].grid(column=column_index, row=row_index, sticky=tk.W, pady=2, rowspan=rowspan, columnspan=columnspan)
    
    #makes it kinda swoopy
    col_count, row_count = WINDOW.grid_size()
    
    for col in range(col_count):
        WINDOW.columnconfigure(col, weight=30)
    
    #for row in range(row_count):
        #WINDOW.rowconfigure(row, weight=1)


def destroy(widget_list):
    """Will delete every widget in the widget list
    
    Args:
        widget_list (list): dim1 = each line, dim2 = each widget. Each widget has attributes.
            - "widget": the widget object 
    """

    for row in widget_list:
        for widget in row:
            widget["widget"].destroy()
