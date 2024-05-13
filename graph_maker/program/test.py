import matplotlib.pyplot as plt

def string_to_coord(string):
    xy = string.split(",")
    
    for i in range(len(xy)):
        xy[i] = float(xy[i].strip())
    xy = tuple(xy)

    return xy
        


def plot_display(fig, ax, data):
    #For each plot, it will display the stuff

    #annotations
    if data["annotation_xy"] != "":
        text = data["annotation_text"]
        xy = string_to_coord(data["annotation_xy"])
        
        if data["annotation_arrow"] != "" and data["annotation_arrow_xy"] != "":
            arrow_xy =  string_to_coord(data["annotation_arrow_xy"])
            
            ax.annotate(text, arrow_xy, xy, arrowprops={"facecolor":"black"})

        else:
            ax.annotate(text, xy)
    
    #axis / yaxis limit
    if data["x_limits"] != "":
        xmm = string_to_coord(data["x_limits"])
        ax.set_xbound(xmm)
    
    if data["y_limits"] != "":
        ymm = string_to_coord(data["y_limits"])
        ax.set_ybound(ymm)

    #xaxis / yaxis label
    xLabel = data["x_label"]
    ax.set_xlabel(xLabel)

    yLabel = data["y_label"]
    ax.set_ylabel(yLabel)

    #title
    title = data["title"]
    ax.set_title(title)

    #ticks
    if 'selected' in data["minor_ticks"]:
        ax.minorticks_on()

    if data["tick_size"] != "":
        tick_size = float(data["tick_size"])
        ax.tick_params(labelsize=tick_size)

    #legend
    if 'selected' in data["legend"]:
        ax.legend()

    return fig, ax

def test(data):
    """Will just return whatever figure type
    it is given without any data / other 
    attributes added in
    """

    #widith / height
    width = float(data["fig_width"])
    height = float(data["fig_height"])
    wh = [width, height]

    #Figure type
    if data["fig_type"] == "single":
        fig, ax = plt.subplots(figsize=wh)
    elif data["fig_type"] == "multiple":
        row = int(data["row_c"])
        column = int(data["column_c"])
        
        fig, axes = plt.subplots(row, column, figsize=wh)
    elif data["fig_type"] == "mosaic":
        text = data["mosaic"].rstrip()

        mosaic_list = [[]]
        for char in text:
            if char != "\n":
                mosaic_list[-1].append(char)
            else:
                mosaic_list.append([])
        
        fig, axes = plt.subplot_mosaic(mosaic_list, figsize=wh)
    
    #for each graph in figure
    if data["fig_type"] == "multiple" or data["fig_type"] == "mosaic":
        for i,ax in enumerate(axes):
            dat2 = data["graphs"][i]
            fig, ax = plot_display(fig, ax, dat2)
    else:
        dat2 = data["graphs"][0]
        fig, ax = plot_display(fig, ax, dat2)
 
    plt.show()
