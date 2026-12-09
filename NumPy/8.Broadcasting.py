import numpy as np

# Broadcasting : It is a mechanism that allows us to perform element-wise operations between arrays of different shapes.provided their dimensions are compatible

# Conditions :
# 1.They are equal in shape
# 2. One of them is one
# 3. If one shape has fewer dimensions, Numpy treats its missing entry be 1

# 1D arrays
vector=np.array([1,2,3,4,5])
add_result=vector+5
print("Shape :",vector.shape)
print(add_result)

arr1=np.array([10,11,12,13,15])
add_result_2=vector + arr1
print("Shape :",arr1.shape)
print(add_result_2)

# 2D matrices
matrix = np.array([
    [10, 20, 30],
    [40, 50, 60]
])
vector_m=np.array([1,2,3])
print("Shape of the matrix :",matrix.shape)     #(2,3)
print("Shape of the Vector :",vector_m.shape)

result=matrix+vector_m
print(result)

# Column vector example
matrix_1 = np.array([
    [10, 20, 30],
    [40, 50, 60]
])

column = np.array([
    [100],
    [200]
])

print("Shape of Matrix 1 :",matrix_1.shape)         #(2,3)
print("Shape of the Column Matrix :",column.shape)  #(2,1)

print("Addition of Both matrices :\n",matrix_1 + column)