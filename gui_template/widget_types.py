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
    """In widget list you put:
    1) Different lists for each row.
    2) Each row has a dictionary(s) for each widget on that row
    3) Each dictionary has (1) widget object (2?) widget name in data obj (3?) how many columns in takes up
        - If it is a radiobutton, it also has a second 'string' object that connects the attached buttons
    Then when place_widget() is run, it places them
    And when save_data() is run, it will take data stored in each widget and put it in data object 
        - Uses the name put in the dictionary as the property name
        - Some widget types (checkbutton) have weird values stored, so be careful
    """

    
    #create radio buttons
    #Note: radiobuttons are weird since they are stored in the 'button_var' for data, but to be displayed you use 'button', so both are in the widget_list append
    #   'button_var' is the same between each button in the chain
    button_var = tk.StringVar(WINDOW, value=1) #This is what is given to each connected radiobutton linking them together

    button = ttk.Radiobutton(text="Text to display", variable = button_var, value = "what is stored in button var", command="") #In command put lambda:[function]()
    widget_list.append([{"widget":button,"name":"name in data obj","button_var":button_var,"columnspan":2}])
    
    button = ttk.Radiobutton(text="Text to display", variable = button_var, value = "what is stored in button var", command="")
    widget_list.append([{"widget":button,"name":"name in data obj (same)","button_var":button_var,"columnspan":2}])



    #create a label
    label = ttk.Label(WINDOW, anchor=tk.CENTER, text="submit")
    widget_list.append([{"widget":label,"columnspan":1}])



    #create a button
    button = ttk.Button(WINDOW, text="Click me!", command="") #In command put lambda:[function]()
    widget_list.append([{"widget":button,"columnspan":1}])



    #create a checkbox
    #Note: Checkbuttons value in data is a tuple of many strings. The one you want is "selected". So use if "selected" in data["name"] to see if selected.
    check_var = tk.IntVar(WINDOW, value="0") #The value of the check button
    var1["test2"] = check_var #This is to make it update???
    
    button = ttk.Checkbutton(WINDOW, text="Text", variable=check_var, command="") #In command put lambda:[function]()
    widget_list.append([{"widget":button,"name":"name in data object","columnspan":1}])


    
    #create a 'combobox' or list of possible entries
    combo = ttk.Combobox(textvariable=tk.StringVar(WINDOW))
    combo['values'] = ("each","different","value")
    combo.set("which value to be selected")
    widget_list.append([{"widget":combo,"name":"name in data object","columnspan":1}])



    #create an entry (small text entry field)
    entry = ttk.Entry(WINDOW, text = 'i dont think matters but idk')
    entry.delete(0, tk.END)
    entry.insert(0,"value to be inserted ") #these are only required if there is a default value
    widget_list.append([{"widget":entry,"name":"name in data object","columnspan":1}])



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




    ##place widgets
    tkh.place_widgets(WINDOW, widget_list)

    #ensure the WINDOW doesnt dissapear, should be at the end
    WINDOW.mainloop()




if __name__ == "__main__":
    var1 = {}
    go()