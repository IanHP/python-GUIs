import tkinter as tk
import tkinter.ttk as ttk
import tkinter_help as tkh

def go():
    """List of many widget types and examples of how to use them
    """


    #creates the WINDOW
    WINDOW = tk.Tk()

    #edit the WINDOW generally 
    WINDOW.geometry('1000x500')
    WINDOW.title('List of Widgets')

    widget_list = []
    #create radio buttons
    widget_list.append([])
    variable = tk.StringVar(WINDOW, value=1)

    for value in range(0,5):
        text = f"Button {value}"
        int_value = tk.IntVar(WINDOW, value=1)

        button = ttk.Radiobutton(text=text, variable = variable, value = int_value)
        widget_list[-1].append({"widget":button,"columnspan":1})

    #create a label
    label = ttk.Label(WINDOW, anchor=tk.CENTER, text="submit")
    widget_list.append([{"widget":label,"columnspan":1}])

    #create a button
    button = ttk.Button(WINDOW, text="Click me!", command=label.destroy)
    widget_list.append([{"widget":button,"columnspan":1}])

    #create a checkbox
    widget_list.append([])
    for value in range(0,5):
        text = f"Check {value}"
        check_var = tk.IntVar(WINDOW, value=0) #sets up the button var
        var1[value] = check_var    
        button = ttk.Checkbutton(WINDOW, text=text, variable=check_var)
        
        widget_list[-1].append({"widget":button,"columnspan":1})

    #create a 'combobox' or list of possible entries
    combo = ttk.Combobox(textvariable=tk.StringVar(WINDOW))
    combo['values'] = ("1","2","3")
    combo.current(0)
    widget_list.append([{"widget":combo,"columnspan":1}])

    #create an entry (small text entry field)
    entry = ttk.Entry(WINDOW, text = 'Username')
    entry.delete(0, tk.END)
    entry.insert(0,"comm")
    widget_list.append([{"widget":entry,"columnspan":1}])

    #create a large entry (large text entry field)
    text = tk.Text(WINDOW, height=5, width = 52)
    widget_list.append([{"widget":text,"columnspan":10}])

    #create a multi line message
    label = tk.Message(WINDOW, text = "MESSAGEMESSAGEMESSAGEMESSAGE")
    widget_list.append([{"widget":label,"columnspan":1}])

    #create list of numbers
    spinbox = ttk.Spinbox(WINDOW,from_=0,to=100)
    widget_list.append([{"widget":spinbox,"columnspan":1}])

    #create progress bar
    progressbar = ttk.Progressbar(WINDOW,orient=tk.HORIZONTAL,length=100,mode='determinate')
    widget_list.append([{"widget":progressbar,"columnspan":1}])
    progressbar['value'] = 70


    #CREATE AN UPPER MENU
    #create menubar
    menubar = tk.Menu(WINDOW)

    #create a section
    save = tk.Menu(menubar, tearoff=0)
    menubar.add_cascade(label="save", menu=save)
    save.add_command(label = "save", command=None)
    save.add_command(label = "Exit", command=WINDOW.destroy)
    WINDOW.config(menu=menubar)



    #place widgets
    tkh.place_widgets(WINDOW, widget_list)

    #ensure the WINDOW doesnt dissapear, should be at the end
    WINDOW.mainloop()


if __name__ == "__main__":
    var1 = {}
    go()