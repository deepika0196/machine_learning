import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

x = np.linspace(0,5,11)
y = x **3 
plt.scatter(x,y)
plt.show()

plt.boxplot(y)
#Boxplot is a standardized way of displaying the distribution of data based on a five number summary: minimum, first quartile, median, third quartile, and maximum.
plt.show()

#Saving the plot 
fig = plt.figure()
ax = fig.add_axes([0.1,0.1,0.8,0.8])
ax.plot(x,y)
plt.savefig("basicplot.png")

