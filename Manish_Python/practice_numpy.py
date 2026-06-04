import numpy as np
# # Create a 1D array
# array_1d = np.array([1, 2, 3, 4,    5]) 
# print("1D Array:")
# print(array_1d)
# print("Shape of 1D Array:", array_1d.shape) # Output: (5,) it means 5 elements in the array

# # Create a 2D array
# array_2d = np.array([[1, 2, 3], [4, 5, 6]])     
# print("\n2D Array:")
# print(array_2d)
# print("Shape of 2D Array:", array_2d.shape) # Output: (2, 3) it means 2 rows and 3 columns

# # Create a 3D array
# array_3d = np.array([[[1, 2], [3, 4]], [[5, 6], [7, 8]]])
# print("\n3D Array:")    
# print(array_3d)
# print("Shape of 3D Array:", array_3d.shape) # Output: (2, 2, 2) it means 2 blocks, each with 2 rows and 2 columns

# #identity matrix
# identity_matrix = np.eye(4) #eye() function creates an identity matrix of the specified size
# print("\nIdentity Matrix:") 
# print(identity_matrix)

# #ones and zeros
# ones_array = np.ones((3, 3)) #ones() function creates an array filled with ones
# print("\nOnes Array:")
# print(ones_array)

# zeros_array = np.zeros((2, 4)) #zeros() function creates an array filled with zeros
# print("\nZeros Array:")
# print(zeros_array)

#Question 1
data=np.random.randint(1,11, size=(3,3)) #randint() function generates random integers between the specified range (1 to 10 in this case) and creates an array of the specified size (3x3 in this case)
print("\n3x3 Array with random integers between 1 and 10:")
print(data)

data[:,2]=1 #Set the third column of the array to 1
print("\n3x3 Array after setting the third column to 1:")
print(data)

data2=np.fill_diagonal(data, 0) #fill_diagonal() function fills the main diagonal of the array with the specified value (0 in this case)
print("\n3x3 Array after filling the diagonal with 0:")
print(data)

# Question 2 
# data6=np.random.randint(1,37, size=(6,6))  
# print("\n6x6 Array with random integers between 1 and 36:")
# print(data6)

# print(data6[2:5,1:4])#subarray from row 2 to 4 and column 1 to 3 (inclusive)


data5=np.random.randint(1,20, size=(5,5)) 
print("\n5x5 Array with random integers between 1 and 20:")
print(data5)

bordered_elements = np.concatenate((data5[0, :], data5[-1, :], data5[:, 0], data5[:, -1]))   #concatenate() function is used to join arrays along a specified axis
print("\nBorder elements:")
print(bordered_elements)

# print("First row ",data5[0])#first row of the array
# print("First column ",data5[:,0])#first column of the array
# print("Last row ",data5[4])#last row 
# print("Last column ",data5[:,4])#last column of the array

#QUestion3
data4=np.random.randint(1,10, size=(4,4))
print("\n4x4 Array with random integers between 1 and 9:")
print(data4)

#Rowwise sum
rowwise_sum = np.sum(data4, axis=1) #axis=1 means we want to sum across rows
print("\nRow-wise Sum:")
print(rowwise_sum)

#Columnwise sum
columnwise_sum = np.sum(data4, axis=0) #axis=0 means we want to sum across columns
print("\nColumn-wise Sum:")
print(columnwise_sum)

data3=np.random.randint(1,11, size=(3,4))
print("\n3x4 Array with random integers between 1 and 10:")
print(data3)    

#Mean of the array
mean_value = np.mean(data3) #mean() function calculates the average of all elements in the array
print("\nMean of the array:", mean_value)

#Normalization of the array (scale the values to a range of 0 to 1)
normalized_data = (data3 - np.min(data3)) / (np.max(data3) - np.min(data3)) #Normalization formula
print("\nNormalized Array:")
print(normalized_data)