import matplotlib.pyplot as plt
import numpy as np

def create_figure():
    """These create and edit the main
    figure
    """

    #Initilize the figure
    fig, ax = plt.subplots() #creates a figure with one subplot
    fig, axes = plt.subplots(nrows=2, ncols=2) #creates a figure with 4 subplots.
        # Note: When it is a cube, you must use [][] under axes to refer to it. When it is a line, just []
    fig, axes = plt.subplot_mosaic([["a","a","b"],["a","a","b"]]) #creates a figure with differently sized plots
        # Note: this are refered to in a 1D list of when they are first mentioned or a dictionary of them
    
    #Some important arguments for the above
    fig, ax = plt.subplots(
        figsize=[6.4,4.8] #change size of the figure  
    )

def create_subplot(ax, axes):
    """These edit the different graphs in the figure.

    """

    #Object examples. Ax will be used below but if a figure has multiple subplots, the other variation should be used
    ax, axes[0], axes[0][0], axes['a']

    #Titles, labels and bounds
    ax.set_xlabel("X label")
    ax.set_ylabel("Y label")
    ax.set_title("Title")
    ax.set_xbound([0.0,10.0])
    ax.set_ybound([0.0,10.0])

    #Ticks and legend
    ax.minorticks_on() 
    ax.tick_params(
        labelsize=12,
        )
    ax.legend(
        loc="upper left",
        fontsize=12,
        labelcolor="red",
        title=None,
        title_fontsize=None,
        draggable=False
    ) #set labels / colors when graphing the data

    #Annotations
    ax.annotate("Annotation", [5,5], [3,3], arrowprops={{"facecolor":"black"}}) #creates arrow pointing from 3,3 to 5,5
    ax.annotate("Annotation", [5,5]) #Creates text at 5,5

    #Text special arguments (arguments that can be passed to any method that adds text to graph)
    ax.set_xlabel(
        color="red",
        fontsize=12.0,
        fontweight="bold"
    )

def graph_data(ax):
    """These are used to create different data visualization in each subplot (There can be multiple of these in 1 subplot!)
    """
    
    x_data = []
    y_data = []
    size_data = []
    color_data = []
    
    #plot: creates a basic line graph
    ax.plot(x=x_data, y=y_data,
            color="red",
            linestyle="-",
            linewidth=2.0,
            label="Label for Legend")
    
    #scatter: creates a scatter plot
    ax.scatter(x=x_data, y=y_data,
               s=size_data, #an list, same length as x/y, that is used to determine size of each dot
               c = color_data, #same, but for color. Note: These can also just be floats.
               marker="o") #list: https://matplotlib.org/stable/api/markers_api.html#module-matplotlib.markers
    
    #stairs: creates a histogram type thing
    hist, bins = np.histogram(x_data, bins=3) #creates hist: height of each bar, and bins: each edge of the bars
    ax.stairs(hist, bins, 
              color="blue",
              fill=False)

def example_figure():
    #create figure
    fig, axes = plt.subplots(1, 1, figsize=[8.0, 8.0])

    #Setup subplot
    axes.annotate("Annotation!", (5.0, 5.0))
    axes.set_xbound((0.0, 10.0))
    axes.set_ybound((0.0, 10.0))
    axes.set_xlabel("The X Axis")
    axes.set_ylabel("The Y Axis")
    axes.set_title("Graph 1")
    axes.minorticks_on()
    axes.legend()

    #plot data
    x_data = np.loadtxt(r"graph_maker\test\testx.csv",delimiter=",")
    y_data = np.loadtxt(r"graph_maker\test\testy.csv",delimiter=",")
    axes.plot(x_data, y_data, color="#1F77B4", linestyle="solid", marker="none")

    plt.show()