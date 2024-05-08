def plot_num(data):
    """Will determine the number of plots
    based on what was input

    Args:
        data (dict): the general tkinter.help data 
    """

    if data["fig_type"] == "single":
        return 1
    elif data["fig_type"] == "multiple":
        return int(data["row_c"]) * int(data["column_c"])
    elif data["fig_type"] == "mosaic":
        mostr = data["mosaic"]
        mostr = mostr.replace("\n","")
        return len(set([*mostr]))
