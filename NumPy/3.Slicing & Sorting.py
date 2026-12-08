import numpy as np

# Slicing in Vector
vector=np.array([45,32,78,90,3,6,12])
print("Original Vector :",vector)
print(vector[:])
print(vector[3:5])
print(vector[-7:-4])
print(vector[0:-3])

# Slicing in 2D matrix
matrix=np.array([[12,14,67],
                 [5,3,8],
                 [56,3,67]])
print("=====Original Matrix=====\n",matrix)
print(matrix[1])
print(matrix[:,2])
print(matrix[0:2,1:2])

# Sorting of the vector
ascending=np.sort(vector)
descending=np.sort(vector)[::-1]
print("Ascending Order :",ascending)
print("Descending Order :",descending)

# Sorting of the matrix
col_ascending=np.sort(matrix,axis=0)          # Axis=0=Column Order
col_descending=np.sort(matrix,axis=0)[::-1,:]
rows_ascending=np.sort(matrix,axis=1)            # Axis=1=Row order
rows_descending=np.sort(matrix,axis=1)[:,::-1]

print("\n=====SORTING BY COLUMN====\n",col_ascending)
print("Descending Order :\n",col_descending)
print("\n====SORTING BY ROW=====\n",rows_ascending)
print("Descending Order :\n",rows_descending)