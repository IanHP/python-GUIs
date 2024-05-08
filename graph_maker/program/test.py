import matplotlib.pyplot as plt

def test(data):
    """Will just return whatever figure type
    it is given without any data / other 
    attributes added in
    """

    #widith / height
    width = float(data["fig_width"])
    height = float(data["fig_height"])
    wh = [width, height]

    #If single
    if data["fig_type"] == "single":
        fig, ax = plt.subplots(figsize=wh)
        plt.show()
    elif data["fig_type"] == "multiple":
        row = int(data["row_c"])
        column = int(data["column_c"])
        
        fig, ax = plt.subplots(row, column, figsize=wh)
        plt.show()
    elif data["fig_type"] == "mosaic":
        text = data["mosaic"].rstrip()

        mosaic_list = [[]]
        for char in text:
            if char != "\n":
                mosaic_list[-1].append(char)
            else:
                mosaic_list.append([])
        
        fig, ax = plt.subplot_mosaic(mosaic_list, figsize=wh)
        plt.show()
