from . import test
import matplotlib.pyplot as plt

def write_fig(file, data):
    
    #setup width/height
    width = float(data["fig_width"])
    height = float(data["fig_height"])
    wh = f"[{width}, {height}]"
    file.write(f'import matplotlib.pyplot as plt\nimport numpy as np\n')


    ##Write the different figure types and start it's subplots
    if data["fig_type"] == "single":
        file.write(f"fig, ax = plt.subplots(figsize={wh})\n")

        dat2 = data["graphs"][0]
        write_subplot(file, dat2, graph='1')
    
    elif data["fig_type"] == "multiple":
        row = int(data["row_c"]) #number of rows / columns
        column = int(data["column_c"])

        file.write(f"fig, axes = plt.subplots({row}, {column}, figsize={wh})\n")

        for index, subplot_data in enumerate(data["graphs"]):
             write_subplot(file, subplot_data, graph='2', row=row, column=column, index=index)   
    
    elif data["fig_type"] == "mosaic":
        text = data["mosaic"].rstrip() #create mosaic list
        mosaic_list = [[]]
        for char in text:
            if char != "\n":
                mosaic_list[-1].append(char)
            else:
                mosaic_list.append([])
        
        file.write(f"fig, axes = plt.subplot_mosaic({mosaic_list}, figsize={wh})\n")

        for index, subplot_data in enumerate(data["graphs"]):
             write_subplot(file, subplot_data, graph='3', index=index)  
    
    file.write("\nplt.show()")

def write_subplot(file, data, graph="1", row=None, column=None, index=1):
    file.write('\n\n')

    #subplot title
    if graph == "1": #if single graph
        obj = "ax"
    elif graph == "2": #if multi graph
        if row > 1 and column > 1: #if multi graph, multi dim array
            column_i = index % column
            row_i = index // column
            obj = f"axes[{row_i}][{column_i}]"
        else: #if multi graph, single dim array
            obj = f"axes[{index}]"
    elif graph == "3": #if mosaic graph
        obj = f"axes[{index}]"

    ##Write everything
    #annotations
    if data["annotation_xy"] != "":
        text = data["annotation_text"]
        xy = test.string_to_coord(data["annotation_xy"])
    
        if data["annotation_arrow"] != "" and data["annotation_arrow_xy"] != "":
            arrow_xy = test.string_to_coord(data["annotation_arrow_xy"])
            file.write(f'{obj}.annotate("{text}", {arrow_xy}, {xy}, arrowprops={{"facecolor":"black"}})\n')
        else:
            file.write(f'{obj}.annotate("{text}", {xy})\n')

    #axis / yaxis limit
    if data["x_limits"] != "":
        xmm = test.string_to_coord(data["x_limits"])
        file.write(f'{obj}.set_xbound({xmm})\n')
    
    if data["y_limits"] != "":
        ymm = test.string_to_coord(data["y_limits"])
        file.write(f'{obj}.set_ybound({ymm})\n')

    #xaxis / yaxis label
    xLabel = data["x_label"]
    file.write(f'{obj}.set_xlabel("{xLabel}")\n')

    yLabel = data["y_label"]
    file.write(f'{obj}.set_ylabel("{yLabel}")\n')

    #title
    title = data["title"]
    file.write(f'{obj}.set_title("{title}")\n')

    #ticks
    if 'selected' in data["minor_ticks"]:
        file.write(f'{obj}.minorticks_on()\n')

    if data["tick_size"] != "":
        tick_size = float(data["tick_size"])
        file.write(f'{obj}.tick_params(labelsize={tick_size})\n')

    #legend
    if 'selected' in data["legend"]:
        file.write(f'{obj}.legend()\n')

    #data
    for dat2 in data["datas"]:
        write_data(file, dat2, obj)

def write_data(file, data, obj):
    file.write('\n')

    if data["x_file"] != "":
        if data["x_file"].endswith(".csv"):
            file.write(f'x_data = np.loadtxt(r"{data["x_file"]}",delimiter=",")\n')
        else:
            file.write(f'x_data = np.loadtxt(r"{data["x_file"]}")\n')

    if data["y_file"] != "":
        if data["y_file"].endswith(".csv"):
            file.write(f'y_data = np.loadtxt(r"{data["y_file"]}",delimiter=",")\n')
        else:
            file.write(f'y_data = np.loadtxt(r"{data["y_file"]}")\n')
    
    #create different kinds of plots
    file.write('marker_dict = {"none":"none","point":".","circle":"o","triangle down":"v","octagon":"8","square":"s","star":"*"}\n')
    if data["line_color"] == "":
        data["line_color"] = "#1F77B4"
    if data["marker_size"] == "":
        data["marker_size"] = plt.rcParams['lines.markersize'] ** 2

    if data["plot_type"] == "plot":
        file.write(f'marker = marker_dict["{data["marker_style"]}"]\n')
        file.write(f'{obj}.plot(x_data, y_data, color="{data["line_color"]}", linestyle="{data["line_style"]}", marker=marker)\n')
    elif data["plot_type"] == "scatter":
        file.write(f'marker = marker_dict["{data["marker_style"]}"]\n')
        file.write(f'{obj}.scatter(x_data, y_data, c="{data["line_color"]}", marker=marker, s={float(data["marker_size"])})\n')
    elif data["plot_type"] == "bar":
        file.write(f'hist, bins = np.histogram(x_data, bins={int(data["bar_num"])})\n')
        file.write(f'{obj}.stairs(hist, bins, color="{data["line_color"]}")\n')

def start_write(inp_file, data):
    with open(inp_file, mode="w") as file:
        write_fig(file, data)


if __name__ == "__main__":
    file = "test.py"
    data = {
        "fig_type":"multiple",
        "fig_width":"8",
        "fig_height":"8",
        "row_c":"2",
        "column_c":"1",
        "mosaic":"",
        "fig_show":(),
        "fig_save":(),
        "graphs":[
            {"annotation_text":"Annotation!",
            "annotation_xy":"5,5",
            "annotation_arrow":(),
            "annotation_arrow_xy":"",
            "x_limits":"0,10",
            "y_limits":"0,10",
            "x_label":"The X Axis",
            "y_label":"The Y Axis",
            "title":"Graph 1",
            "minor_ticks":("selected"),
            "tick_size":"",
            "legend":("selected"),
            "data_num":"2",
            "datas":[{
                "plot_type":"plot",
                "x_file":r"graph_maker\test\testx.csv",
                "y_file":r"graph_maker\test\testy.csv",
                "line_color":"",
                "line_style":"solid",
                "marker_style":"none",
                "marker_size":"",
                "bar_num":"10"
            },
            {
                "plot_type":"scatter",
                "x_file":r"graph_maker\test\testy.csv",
                "y_file":r"graph_maker\test\testy.csv",
                "line_color":"red",
                "line_style":"solid",
                "marker_style":"point",
                "marker_size":"40",
                "bar_num":"10"
            }]},
            {"annotation_text":"arrow!",
            "annotation_xy":"3,3",
            "annotation_arrow":("selected"),
            "annotation_arrow_xy":"8,8",
            "x_limits":"0,15",
            "y_limits":"0,15",
            "x_label":"X axis?",
            "y_label":"Y axis!",
            "title":"Graph 2",
            "minor_ticks":(),
            "tick_size":"",
            "legend":(),
            "data_num":"2",
            "datas":[{
                "plot_type":"plot",
                "x_file":r"graph_maker\test\testx.csv",
                "y_file":r"graph_maker\test\testy.csv",
                "line_color":"",
                "line_style":"solid",
                "marker_style":"none",
                "marker_size":"",
                "bar_num":"10"
            },
            {
                "plot_type":"bar",
                "x_file":r"graph_maker\test\testx.csv",
                "y_file":r"graph_maker\test\testx.csv",
                "line_color":"blue",
                "line_style":"solid",
                "marker_style":"",
                "marker_size":"",
                "bar_num":"3"
            }]}
        ]
    }
    start_write(file, data)