import matplotlib.pyplot as plt
import numpy as np
fig, ax = plt.subplots(figsize=[6.4, 4.8])


ax.set_xbound((-4.0, 4.0))
ax.set_ybound((-4.0, 4.0))
ax.set_xlabel("Residue #")
ax.set_ylabel("ddG")
ax.set_title("Title")

x_data = np.loadtxt(r"x_file")
y_data = np.loadtxt(r"y_file")
marker_dict = {"none":"none","point":".","circle":"o","triangle down":"v","octagon":"8","square":"s","star":"*"}
marker = marker_dict["point"]
ax.scatter(x_data, y_data, c="#1F77B4", marker=marker, s=36.0)

plt.show()