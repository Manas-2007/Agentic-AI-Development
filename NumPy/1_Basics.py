import numpy as np

# .array() method to create arrays
vector=np.array([1,2,3,4])
matrice=np.array([[1,2,3],[4,5,6]])

print("Vector/1D Array : ",vector)
print("Matrice : \n",matrice)

# List vs Numpy array multiplication behaviour
py_list=[1,2,3,4,5]
np_array=np.array([1,2,3,4,5])              # Perform Scalar multiplication

print("Python Multiplication :",py_list*2)
print("Numpy Multiplication :",np_array*2)

# Python .range() vs Numpy .arange() method
py_range=[i for i in range(20)]
np_arange=np.arange(20)
np_sequence=np.arange(5,30,2)

print("Python Range :",py_range)
print("Numpy Range :",np_arange)
print("Sequence Array :",np_sequence)

# Zero,Ones,Scalar Matrix Creation
zero_matrix=np.zeros((3,4))
ones_matrix=np.ones((3,4))
scalar_matrix=np.full((3,4),9)

print("======ZERO MATRIX=====\n",zero_matrix)
print("======ONES MATRIX=====\n",ones_matrix)
print("======SCALAR MATRIX====\n",scalar_matrix)

# Random Matrix Generation (value between 0 and 1)
random_matrix=np.random.random((3,4))
print("Random Vector :",random_matrix)

# Data type conversions using .astype(new_data_type)
a=np.array([1,2,3,4,5])
converted_dtype=a.astype(float)
print("\n====DATA TYPE CONVERSIONS====")
print("Original :",a.dtype)
print("New Type :",converted_dtype.dtype)
print("Original :",a.dtype)  # Doesn't change the original array data type
