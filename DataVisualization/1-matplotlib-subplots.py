import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


#Matplotlib basics
x = np.linspace(0, 5, 11)
y = np.sin(x)
print(x)
z= x **3
plt.plot(x, y)
plt.show()


plt.title("Hello")
plt.xlabel("Chacha")
plt.ylabel("Chachi")
plt.show()

#Subplots in Matplotlib
plt.subplot(2,2,1)
plt.plot(x,y)
plt.subplot(2,2,4)
plt.plot(x,y)
plt.subplot(2,2,3)
plt.plot(y,x)
plt.subplot(2,2,2)
plt.plot(x**2,x**2)
plt.show()

#figsize is a tuple of the width and height of the figure in inches dpi is the dots-per-inch (pixel per inch)
plt.figure(figsize=(8,4), dpi=100)
plt.plot(x,y)   
plt.show()

#Pandas basics
data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'David'],   
    'Age': [25, 30, 35, 40],}
