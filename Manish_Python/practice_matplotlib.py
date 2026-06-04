import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5]
y = [2, 3, 5, 7, 11]
plt.plot(x, y, marker='o')  # Plotting the points with a line and markers
plt.title('Line Plot Example')  # Adding a title to the plot
plt.xlabel('X-axis')  # Labeling the x-axis
plt.ylabel('Y-axis')  # Labeling the y-axis
plt.grid()  # Adding a grid to the plot
plt.show()  # Displaying the plot
