import numpy as np

# data3=np.random.randint(1,11, size=(3,3))

# #add 1d array to 2d array by broadcasting
# print("\n3x3 Array with random integers between 1 and 10:")
# print(data3)    

# one_d_array = np.array([1, 2, 3]) #1D array with 3 elements
# print("\n1D Array:")
# print(one_d_array)

# #Broadcasting: adding the 1D array to each row of the 2D array
# result = data3 + one_d_array
# print("\nResult of adding 1D array to 2D array using broadcasting:")
# print(result)

# #determinat of data3
# determinant = np.linalg.det(data3) #np.linalg.det() function calculates the determinant of a square matrix
# print("\nDeterminant of the 3x3 array:")
# print(determinant)

# #inverse of data3
# inverse = np.linalg.inv(data3) #np.linalg.inv() function calculates the inverse of a square matrix
# print("\nInverse of the 3x3 array:")
# print(inverse)

# #eigenvalues and eigenvectors of data3
# eigenvalues, eigenvectors = np.linalg.eig(data3) #np.linalg.eig() function calculates the eigenvalues and right eigenvectors of a square array
# print("\nEigenvalues of the 3x3 array:")
# print(eigenvalues)

# print("\nEigenvectors of the 3x3 array:")
# print(eigenvectors)

# #matrix multiplication of data3 with its inverse
# matrix_multiplication = np.dot(data3, inverse) #np.dot() function performs matrix multiplication
# print("\nMatrix multiplication of the 3x3 array with its inverse:")
# print(matrix_multiplication)

# #Reshape the matrix
# reshaped_data3 = data3.reshape(1, 9) #Reshape the 3x3 matrix into a 1x9 matrix
# print("\nReshaped 3x3 array into 1x9 array:")
# print(reshaped_data3)

# #Again reshape into 9,1
# reshaped_data3_again = reshaped_data3.reshape(9, 1) #Reshape the 1x9 matrix back into a 9x1 matrix
# print("\nReshaped 1x9 array back into 9x1 array:")
# print(reshaped_data3_again)

# #Flatten the matrix
# flattened_data3 = data3.flatten() #Flatten the 3x3 matrix into a 1D array
# print("\nFlattened 3x3 array into 1D array:")
# print(flattened_data3)

#Question 8 

array = np.random.randint(1, 21, size=(5, 5))
print("Original array:")
print(array)

# Use fancy indexing to extract the elements at the corners of the array
corners = array[[0, 0, -1, -1], [0, -1, 0, -1]]
print("Corner elements:")
print(corners)

# Use boolean indexing to set all elements greater than 10 to 10
array[array > 10] = 10
print("Modified array:")
print(array)

data_type = [('name', 'U10'), ('age', 'i4'), ('weight', 'f4')]
data = np.array([('Alice', 25, 55.5), ('Bob', 30, 85.3), ('Charlie', 20, 65.2)], dtype=data_type)
print("Original array:")
print(data)

# Create a structured array with fields 'x' and 'y'
data_type = [('x', 'i4'), ('y', 'i4')]
data = np.array([(1, 2), (3, 4), (5, 6)], dtype=data_type)
print("Original array:")
print(data)