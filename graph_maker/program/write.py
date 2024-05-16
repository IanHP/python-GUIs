def write_fig(file, data):
    
    #setup width/height
    width = float(data["fig_width"])
    height = float(data["fig_height"])
    wh = f"[{width}, {height}]"

    ##Write the different figure types and start it's subplots
    if data["fig_type"] == "single":
        file.write(f"fig, ax = plt.subplots(figsize={wh})")

        dat2 = data["graphs"][0]
        fig, ax = write_subplot(file, fig, ax, dat2, type='1')
    
    elif data["fig_type"] == "multiple":
        row = int(data["row_c"]) #number of rows / columns
        column = int(data["column_c"])

        file.write(f"fig, axes = plt.subplots({row}, {column}, figsize={wh})")

        for index, subplot_data in enumerate(data["graphs"]):
            fig, ax = write_subplot(file, fig, ax, subplot_data, type='2', row=row, column=column, index=index)   
    
    elif data["fig_type"] == "mosaic":
        text = data["mosaic"].rstrip() #create mosaic list
        mosaic_list = [[]]
        for char in text:
            if char != "\n":
                mosaic_list[-1].append(char)
            else:
                mosaic_list.append([])
        
        file.write(f"fig, axes = plt.subplot_mosaic({mosaic_list}, figsize={wh})")

        for index, subplot_data in enumerate(data["graphs"]):
            fig, ax = write_subplot(file, fig, ax, subplot_data, graph='3', index=index)  

def write_subplot(file, fig, ax, data, graph="1", row=None, column=None, index=1):
    file.write('\n')

    #subplot title
    if graph == "1": #if single graph
        obj = "ax"
    elif graph == "2": #if multi graph
        if row > 1 and column > 1: #if multi graph, multi dim array
            column = index % column
            row = index // column
            obj = f"axes[{row}][{column}]"
        else: #if multi graph, single dim array
            obj = f"axes[{index}]"
    elif graph == "3": #if mosaic graph
        obj = f"axes[{index}]

    ##Write everything

    

def start_write():
    with open("output.py", mode="w") as file:
        write_fig(file, data)