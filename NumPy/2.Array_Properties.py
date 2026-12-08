import numpy as np

# Vector vs Matrix vs Tensor
number=np.array(True)
vector=np.array([1,2,3,4,"5"])
matrix=np.array([[1,2,3],[4,5,5]])
tensor=np.array([[[1.1,2,3],[4,5,6]],
                 [[3,9,7],[2,4,7]]])


# Dimensions of the data sets
print(f"Dimension of Number : {number.ndim}")
print(f"Dimension of vector : {vector.ndim}")
print(f"Dimension of Matrix : {matrix.ndim}")
print(f"Dimension of Tensor : {tensor.ndim}")

# Data Types of the data sets
print("\n\n")
print(f"Data Type of Number : {number.dtype}")
print(f"Data Type of Vector : {vector.dtype}")
print(f"Data Type of Matrix : {matrix.dtype}")
print(f"Data Type of tensor : {tensor.dtype}")

# Size of the data sets (Total Numbe of Elements)
print("\n\n")
print(f"Size of the Number : {number.size}")
print(f"Size of the Vector : {vector.size}")
print(f"Size of the Matrix : {matrix.size}")
print(f"Size of the Tensor : {tensor.size}")

# Shape of the data sets (rows,columns)
print("\n\n")
print(f"Shape of the Number : {number.shape}")
print(f"Shape of the Vector : {vector.shape}")
print(f"Shape of the Matrix : {matrix.shape}")
print(f"Shape of the Tensor : {tensor.shape}")

# .reshape() method (used to change the dimension of the array)
array=np.arange(20)
reshaped_array=array.reshape((4,5))
print("\n\nOriginal Array :",array)
print(f"Reshaped Array :\n {reshaped_array}")

# .flatten() method (used to convert the array into 1D flat array (DOESN'T CHANGE ORIGINAL ARRAY, INSTEAD RETURNS A COPY))
flatten_array=reshaped_array.flatten()
print("\n\nFlattened Array :",flatten_array)
print("Original Reshaped Array :\n",reshaped_array)

# .ravel() method (used to convert the array in 1D flat array (Returns a view when possible, otherwise a copy))
ravelled_array=reshaped_array.ravel()
print("\n\nRavelled Array :",ravelled_array)
print("Original Reshaped Array :\n",reshaped_array)

# .T property (transpose of the matrix)
transposed=reshaped_array.T
print("\n\nOriginal Reshaped Matrix :\n",reshaped_array)
print("Shape :",reshaped_array.shape)
print("Transposed Matrix :\n",transposed)
print("Shape :",transposed.shape)