import matplotlib.pyplot as plt
import numpy as np
fig, axes = plt.subplots(2, 1, figsize=[8.0, 8.0])


axes[0].annotate("Annotation!", (5.0, 5.0))
axes[0].set_xbound((0.0, 10.0))
axes[0].set_ybound((0.0, 10.0))
axes[0].set_xlabel("The X Axis")
axes[0].set_ylabel("The Y Axis")
axes[0].set_title("Graph 1")
axes[0].minorticks_on()
axes[0].legend()

x_data = np.loadtxt(r"graph_maker\test\testx.csv",delimiter=",")
y_data = np.loadtxt(r"graph_maker\test\testy.csv",delimiter=",")
marker_dict = {"none":"none","point":".","circle":"o","triangle down":"v","octagon":"8","square":"s","star":"*"}
marker = marker_dict["none"]
axes[0].plot(x_data, y_data, color="#1F77B4", linestyle="solid", marker=marker)

x_data = np.loadtxt(r"graph_maker\test\testy.csv",delimiter=",")
y_data = np.loadtxt(r"graph_maker\test\testy.csv",delimiter=",")
marker_dict = {"none":"none","point":".","circle":"o","triangle down":"v","octagon":"8","square":"s","star":"*"}
marker = marker_dict["point"]
axes[0].scatter(x_data, y_data, c="red", marker=marker, s=40.0)


axes[1].annotate("arrow!", (8.0, 8.0), (3.0, 3.0), arrowprops={"facecolor":"black"})
axes[1].set_xbound((0.0, 15.0))
axes[1].set_ybound((0.0, 15.0))
axes[1].set_xlabel("X axis?")
axes[1].set_ylabel("Y axis!")
axes[1].set_title("Graph 2")

x_data = np.loadtxt(r"graph_maker\test\testx.csv",delimiter=",")
y_data = np.loadtxt(r"graph_maker\test\testy.csv",delimiter=",")
marker_dict = {"none":"none","point":".","circle":"o","triangle down":"v","octagon":"8","square":"s","star":"*"}
marker = marker_dict["none"]
axes[1].plot(x_data, y_data, color="#1F77B4", linestyle="solid", marker=marker)

x_data = np.loadtxt(r"graph_maker\test\testx.csv",delimiter=",")
y_data = np.loadtxt(r"graph_maker\test\testx.csv",delimiter=",")
marker_dict = {"none":"none","point":".","circle":"o","triangle down":"v","octagon":"8","square":"s","star":"*"}
hist, bins = np.histogram(x_data, bins=3)
axes[1].stairs(hist, bins, color="blue")

plt.show()